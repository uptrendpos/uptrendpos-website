<?php
/**
 * 1.8.4 (5 Dec 2026): Catalog counts.
 *
 * Abdul types the real number of ready products the app has for a business type (e.g. 1129)
 * in UpTrendPos -> Catalog Counts. The site then shows the rounded figure ("1,100+") everywhere:
 * the business type's own page (EN + Urdu twin), menus, Home / hub cards, Urdu labels and llms.txt.
 *
 * How it stays safe:
 * - Page code is never edited. The number written in a page today is the "page value" (taken from
 *   the registry line, e.g. "1,100+ products, qist"). At render time the page value is swapped for
 *   the new figure only (a) on that type's own page and (b) inside links that point to that type.
 * - Empty field = keep what the page says. Nothing changes until a number is saved.
 * - Every save is logged (who, when, old -> new) and clears the page cache.
 */

if ( ! defined( 'ABSPATH' ) ) {
	exit;
}

const UTPK_CAT_TOTAL_BASE = '38,000+';

/* ---------- data ---------- */

function utpk_cat_raw_types() {
	static $t = null;
	if ( null === $t ) {
		$d = json_decode( (string) file_get_contents( UTPK_DIR . 'data/industries.json' ), true ); // phpcs:ignore WordPress.WP.AlternativeFunctions
		$t = array();
		foreach ( (array) ( $d['types'] ?? array() ) as $x ) {
			$t[ $x['slug'] ] = $x;
		}
	}
	return $t;
}

function utpk_cat_opt() {
	$o = get_option( 'utpk_catalog', array() );
	$o = is_array( $o ) ? $o : array();
	return wp_parse_args( $o, array( 'types' => array(), 'total' => array(), 'log' => array() ) );
}

/** Rounded figure: 1129 -> "1,100+", 958 -> "950+", 17420 -> "17,000+". */
function utpk_cat_fmt( $n ) {
	$n = (int) $n;
	if ( $n <= 0 ) {
		return '';
	}
	if ( $n >= 10000 ) {
		$r = (int) floor( $n / 1000 ) * 1000;
	} elseif ( $n >= 1000 ) {
		$r = (int) floor( $n / 100 ) * 100;
	} elseif ( $n >= 100 ) {
		$r = (int) floor( $n / 10 ) * 10;
	} else {
		$r = $n;
	}
	return number_format( $r ) . '+';
}

/** The figure written in the page code today (from the registry line). '' = no figure yet. */
function utpk_cat_base( $slug ) {
	$t = utpk_cat_raw_types()[ $slug ] ?? null;
	if ( $t && preg_match( '/^([\d,]+\+)/', (string) $t['line'], $m ) ) {
		return $m[1];
	}
	return '';
}

/** Figure the site should show now ('' = none). */
function utpk_cat_show( $slug ) {
	$o = utpk_cat_opt();
	$n = (int) ( $o['types'][ $slug ]['n'] ?? 0 );
	return $n > 0 ? utpk_cat_fmt( $n ) : utpk_cat_base( $slug );
}

function utpk_cat_total_show() {
	$n = (int) ( utpk_cat_opt()['total']['n'] ?? 0 );
	return $n > 0 ? utpk_cat_fmt( $n ) : UTPK_CAT_TOTAL_BASE;
}

/** slug => [old, new] for every type whose figure changed. */
function utpk_cat_changes() {
	static $c = null;
	if ( null === $c ) {
		$c = array();
		foreach ( utpk_cat_raw_types() as $slug => $t ) {
			$old = utpk_cat_base( $slug );
			$new = utpk_cat_show( $slug );
			if ( '' !== $new && $new !== $old ) {
				$c[ $slug ] = array( $old, $new );
			}
		}
	}
	return $c;
}

/** Registry / menu line with the new figure: "1,100+ products, qist" or "1,100+ products, find any part fast". */
function utpk_cat_line( $slug, $line ) {
	$ch = utpk_cat_changes()[ $slug ] ?? null;
	if ( ! $ch || '' === (string) $line ) {
		return $line;
	}
	list( $old, $new ) = $ch;
	if ( '' !== $old && 0 === strpos( $line, $old ) ) {
		return $new . substr( $line, strlen( $old ) );
	}
	if ( '' === $old && ! preg_match( '/^[\d,]+\+/', $line ) ) {
		return $new . ' products, ' . lcfirst( $line );
	}
	return $line;
}

/* ---------- render ---------- */

/** Replace a figure only where it stands alone ("200+" never matches inside "1,200+"). */
function utpk_cat_sub( $old, $new, $s ) {
	return preg_replace( '#(?<![\d,])' . preg_quote( $old, '#' ) . '#', $new, $s );
}

function utpk_cat_current_slug() {
	if ( ! is_page() ) {
		return '';
	}
	$p = get_queried_object();
	if ( ! $p || empty( $p->ID ) ) {
		return '';
	}
	$en = (string) get_post_meta( $p->ID, '_utpk_en', true );
	$s  = '' !== $en ? $en : (string) $p->post_name;
	return isset( utpk_cat_raw_types()[ $s ] ) ? $s : '';
}

function utpk_catalog_pass( $html ) {
	$changes = utpk_cat_changes();
	$total   = utpk_cat_total_show();
	if ( ! $changes && UTPK_CAT_TOTAL_BASE === $total ) {
		return $html;
	}
	$ur  = function_exists( 'utpk_is_ur' ) && utpk_is_ur();
	$own = utpk_cat_current_slug();
	if ( $own && isset( $changes[ $own ] ) && '' !== $changes[ $own ][0] ) {
		$html = utpk_cat_sub( $changes[ $own ][0], $changes[ $own ][1], $html );
	}
	foreach ( $changes as $slug => $ch ) {
		list( $old, $new ) = $ch;
		$raw  = (string) ( utpk_cat_raw_types()[ $slug ]['line'] ?? '' );
		$hub  = preg_quote( '/' . utpk_brand()['hub_slug'] . '/' . $slug . '/', '#' );
		$html = preg_replace_callback(
			'#<a\b[^>]*href="[^"]*' . $hub . '"[^>]*>.*?</a>#s',
			function ( $m ) use ( $old, $new, $raw, $slug, $ur ) {
				$a = $m[0];
				if ( '' !== $old ) {
					return utpk_cat_sub( $old, $new, $a );
				}
				// No figure in the page yet: registry line -> line with figure, hub card gets a first sentence.
				$a = str_replace( '>' . $raw . '<', '>' . utpk_cat_line( $slug, $raw ) . '<', $a );
				if ( false !== strpos( $a, 'utp-tcard' ) && false === strpos( $a, $new ) ) {
					$lead = $ur ? '<bdi>' . $new . '</bdi> پروڈکٹس تیار۔ ' : $new . ' products ready. ';
					$a    = preg_replace( '#(</strong>\s*<span>)#', '${1}' . $lead, $a, 1 );
				}
				return $a;
			},
			$html
		);
	}
	if ( UTPK_CAT_TOTAL_BASE !== $total ) {
		$html = utpk_cat_sub( UTPK_CAT_TOTAL_BASE, $total, $html );
	}
	return $html;
}

/** Urdu header / footer map: keep translations working when a line changes. */
function utpk_cat_ur_map( $map ) {
	foreach ( utpk_cat_changes() as $slug => $ch ) {
		$raw = (string) ( utpk_cat_raw_types()[ $slug ]['line'] ?? '' );
		$key = '>' . $raw . '<';
		if ( ! isset( $map[ $key ] ) ) {
			continue;
		}
		$val = $map[ $key ];
		if ( '' !== $ch[0] ) {
			$map[ '>' . utpk_cat_line( $slug, $raw ) . '<' ] = utpk_cat_sub( $ch[0], $ch[1], $val );
		} else {
			$map[ '>' . utpk_cat_line( $slug, $raw ) . '<' ] = '><bdi>' . $ch[1] . '</bdi> پروڈکٹس، ' . ltrim( $val, '>' );
		}
	}
	return $map;
}

/** llms.txt: same figures as the pages. */
function utpk_cat_llms( $txt ) {
	$labels = array(
		'pharmacy-pos-software' => 'pharmacy', 'grocery-store-pos-software' => 'grocery', 'cosmetics-store-pos-software' => 'beauty and cosmetics',
		'crockery-shop-pos-software' => 'crockery and household', 'electronics-store-pos-software' => 'electronics, solar and CCTV', 'toy-shop-pos-software' => 'toys and gifts',
		'clothing-store-pos-software' => 'clothing', 'mobile-shop-pos-software' => 'mobile and computer', 'bag-shop-pos-software' => 'bags',
		'undergarments-shop-pos-software' => 'undergarments', 'baby-store-pos-software' => 'baby and diaper', 'perfume-shop-pos-software' => 'perfume',
		'sports-shop-pos-software' => 'sports', 'shoe-store-pos-software' => 'shoes', 'stationery-shop-pos-software' => 'stationery', 'watch-shop-pos-software' => 'watches',
	);
	$add = '';
	foreach ( utpk_cat_changes() as $slug => $ch ) {
		if ( isset( $labels[ $slug ] ) && '' !== $ch[0] ) {
			$txt = preg_replace( '#\b' . preg_quote( $labels[ $slug ], '#' ) . ' ' . preg_quote( $ch[0], '#' ) . '#', $labels[ $slug ] . ' ' . $ch[1], $txt, 1 );
		} elseif ( 'solar-shop-pos-software' !== $slug ) {
			$add .= ', ' . strtolower( (string) ( utpk_cat_raw_types()[ $slug ]['short'] ?? utpk_cat_raw_types()[ $slug ]['name'] ?? $slug ) ) . ' ' . $ch[1];
		}
	}
	if ( '' !== $add ) {
		$txt = preg_replace( '#(watches [\d,]+\+)#', '${1}' . $add, $txt, 1 );
	}
	return utpk_cat_sub( UTPK_CAT_TOTAL_BASE, utpk_cat_total_show(), $txt );
}

/* ---------- save (admin screen + REST) ---------- */

function utpk_cat_save( array $counts, $total = null, $who = '' ) {
	$o     = utpk_cat_opt();
	$now   = time();
	$who   = '' !== $who ? $who : ( wp_get_current_user()->display_name ?: 'system' );
	$types = utpk_cat_raw_types();
	$done  = 0;
	foreach ( $counts as $slug => $n ) {
		if ( ! isset( $types[ $slug ] ) ) {
			continue;
		}
		$n   = '' === $n || null === $n ? 0 : max( 0, min( 1000000, (int) $n ) );
		$cur = (int) ( $o['types'][ $slug ]['n'] ?? 0 );
		if ( $n === $cur ) {
			continue;
		}
		$was = utpk_cat_show( $slug );
		if ( $n > 0 ) {
			$o['types'][ $slug ] = array( 'n' => $n, 'at' => $now, 'by' => $who );
		} else {
			unset( $o['types'][ $slug ] );
		}
		array_unshift( $o['log'], array( 'at' => $now, 'by' => $who, 'slug' => $slug, 'from' => $cur, 'to' => $n, 'shown_from' => $was, 'shown_to' => $n > 0 ? utpk_cat_fmt( $n ) : utpk_cat_base( $slug ) ) );
		$done++;
	}
	if ( null !== $total && '' !== $total ) {
		$t   = max( 0, min( 10000000, (int) $total ) );
		$cur = (int) ( $o['total']['n'] ?? 0 );
		if ( $t !== $cur ) {
			$o['total'] = $t > 0 ? array( 'n' => $t, 'at' => $now, 'by' => $who ) : array();
			array_unshift( $o['log'], array( 'at' => $now, 'by' => $who, 'slug' => '_total', 'from' => $cur, 'to' => $t, 'shown_from' => '', 'shown_to' => $t > 0 ? utpk_cat_fmt( $t ) : UTPK_CAT_TOTAL_BASE ) );
			$done++;
		}
	}
	$o['log'] = array_slice( $o['log'], 0, 40 );
	if ( $done ) {
		update_option( 'utpk_catalog', $o, false );
		if ( function_exists( 'utpk_purge_caches' ) ) {
			utpk_purge_caches();
		}
	}
	return $done;
}

function utpk_cat_rows() {
	$o    = utpk_cat_opt();
	$rows = array();
	foreach ( utpk_cat_raw_types() as $slug => $t ) {
		$rows[] = array(
			'slug'  => $slug,
			'name'  => $t['name'],
			'group' => $t['group'],
			'page'  => utpk_cat_base( $slug ),
			'n'     => (int) ( $o['types'][ $slug ]['n'] ?? 0 ),
			'shown' => utpk_cat_show( $slug ),
			'at'    => (int) ( $o['types'][ $slug ]['at'] ?? 0 ),
			'by'    => (string) ( $o['types'][ $slug ]['by'] ?? '' ),
			'live'  => function_exists( 'utpk_is_live' ) ? utpk_is_live( $slug ) : true,
		);
	}
	return $rows;
}

add_action( 'rest_api_init', function () {
	register_rest_route( 'utpk/v1', '/catalog', array(
		array( 'methods' => 'GET', 'callback' => function () {
			$o = utpk_cat_opt();
			return array( 'types' => utpk_cat_rows(), 'total' => array( 'n' => (int) ( $o['total']['n'] ?? 0 ), 'shown' => utpk_cat_total_show() ), 'log' => array_slice( $o['log'], 0, 10 ) );
		}, 'permission_callback' => 'utpk_api_can' ),
		array( 'methods' => 'POST', 'callback' => function ( WP_REST_Request $r ) {
			$done = utpk_cat_save( (array) $r->get_param( 'counts' ), $r->get_param( 'total' ), 'api' );
			return array( 'changed' => $done, 'types' => utpk_cat_rows(), 'total' => utpk_cat_total_show() );
		}, 'permission_callback' => 'utpk_api_can' ),
	) );
} );

/* ---------- admin screen ---------- */

add_action( 'admin_menu', function () {
	add_submenu_page( 'utpk-seo', 'Catalog Counts', 'Catalog Counts', 'manage_options', 'utpk-catalog', 'utpk_cat_screen' );
}, 20 );

add_action( 'admin_post_utpk_cat_save', function () {
	if ( ! current_user_can( 'manage_options' ) ) {
		wp_die( 'Not allowed.' );
	}
	check_admin_referer( 'utpk_cat_save' );
	$in   = isset( $_POST['cat'] ) ? (array) wp_unslash( $_POST['cat'] ) : array(); // phpcs:ignore WordPress.Security.ValidatedSanitizedInput
	$in   = array_map( function ( $v ) { return '' === trim( (string) $v ) ? 0 : absint( $v ); }, $in );
	$tot  = isset( $_POST['cat_total'] ) ? absint( wp_unslash( $_POST['cat_total'] ) ) : null;
	$done = utpk_cat_save( $in, $tot );
	wp_safe_redirect( admin_url( 'admin.php?page=utpk-catalog&saved=' . (int) $done ) );
	exit;
} );

function utpk_cat_screen() {
	$rows   = utpk_cat_rows();
	$o      = utpk_cat_opt();
	$groups = array();
	foreach ( (array) ( utpk_industries()['groups'] ?? array() ) as $g ) {
		$groups[ $g['id'] ] = $g['name'];
	}
	$by = array();
	foreach ( $rows as $r ) {
		$by[ $r['group'] ][] = $r;
	}
	$with    = count( array_filter( $rows, function ( $r ) { return '' !== $r['shown']; } ) );
	$changed = count( utpk_cat_changes() );
	$last    = 0;
	foreach ( $rows as $r ) {
		$last = max( $last, $r['at'] );
	}
	$saved = isset( $_GET['saved'] ) ? (int) $_GET['saved'] : -1; // phpcs:ignore WordPress.Security.NonceVerification
	?>
	<style>
	.uc{max-width:1180px;margin:18px 20px 40px 0;font-size:14px;color:#14203d}
	.uc *{box-sizing:border-box}
	.uc-hero{background:linear-gradient(115deg,#13286a,#1d4296 60%,#1c3f92);border-radius:18px;padding:26px 28px;color:#fff;display:flex;justify-content:space-between;gap:24px;flex-wrap:wrap;align-items:center}
	.uc-hero h1{color:#fff;font-size:26px;margin:0 0 6px;line-height:1.2}.uc-hero p{margin:0;color:#c9d4f2;max-width:620px;line-height:1.55}
	.uc-stats{display:flex;gap:12px;flex-wrap:wrap}
	.uc-stat{background:rgba(255,255,255,.1);border:1px solid rgba(255,255,255,.18);border-radius:14px;padding:12px 16px;min-width:120px}
	.uc-stat b{display:block;font-size:22px;color:#FFD21F}.uc-stat span{font-size:12px;color:#dfe6fa}
	.uc-note{margin:16px 0;background:#fff8d9;border:1px solid #f0cf4a;border-radius:12px;padding:12px 16px;line-height:1.6}
	.uc-ok{margin:16px 0;background:#e7f6ec;border:1px solid #9bd7ae;border-radius:12px;padding:12px 16px;color:#11632f;font-weight:600}
	.uc-bar{display:flex;gap:12px;align-items:center;margin:18px 0 6px;flex-wrap:wrap}
	.uc-bar input[type=search]{flex:1;min-width:220px;border-radius:10px;border:1px solid #cfd8ea;padding:9px 14px;font-size:14px}
	.uc-chip{border:1px solid #cfd8ea;background:#fff;border-radius:20px;padding:6px 14px;cursor:pointer;font-size:13px}
	.uc-chip.on{background:#1f63e0;color:#fff;border-color:#1f63e0}
	.uc-total{display:flex;gap:18px;align-items:center;background:#fff;border:1px solid #e2e8f4;border-radius:16px;padding:16px 20px;margin:14px 0;flex-wrap:wrap}
	.uc-total h3{margin:0;font-size:15px}.uc-total p{margin:2px 0 0;color:#5a6280;font-size:12.5px}
	.uc h2{font-size:15px;margin:22px 0 10px;color:#13296b;text-transform:uppercase;letter-spacing:.5px}
	.uc-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(270px,1fr));gap:12px}
	.uc-card{background:#fff;border:1px solid #e2e8f4;border-radius:16px;padding:14px 16px;display:flex;flex-direction:column;gap:10px;transition:box-shadow .2s,border-color .2s}
	.uc-card:hover{box-shadow:0 8px 22px rgba(20,40,100,.08)}
	.uc-card.is-dirty{border-color:#FFD21F;box-shadow:0 0 0 3px rgba(255,210,31,.25)}
	.uc-top{display:flex;gap:10px;align-items:center}
	.uc-av{width:36px;height:36px;border-radius:10px;background:#eaf1ff;color:#1f63e0;font-weight:700;display:flex;align-items:center;justify-content:center;flex:none}
	.uc-nm{font-weight:600;line-height:1.3}.uc-nm a{color:inherit;text-decoration:none}.uc-nm small{display:block;color:#7a809a;font-weight:400;font-size:11.5px}
	.uc-row{display:flex;gap:10px;align-items:center}
	.uc-row input{width:132px;border-radius:10px;border:1px solid #cfd8ea;padding:7px 10px;font-size:15px;font-weight:600}
	.uc-prev{font-size:13px;color:#5a6280;white-space:nowrap}.uc-prev b{display:inline-block;background:#13296b;color:#FFD21F;border-radius:20px;padding:3px 10px;font-size:13px;margin-left:4px}
	.uc-meta{display:flex;justify-content:space-between;font-size:12px;color:#7a809a;gap:8px;flex-wrap:wrap}
	.uc-pill{border-radius:20px;padding:2px 9px;font-size:11.5px;font-weight:600}
	.uc-pill.p{background:#eef2fa;color:#4a5170}.uc-pill.c{background:#e7f6ec;color:#11632f}.uc-pill.n{background:#fdeee3;color:#b4551b}
	.uc-save{position:sticky;bottom:0;background:rgba(238,242,250,.95);backdrop-filter:blur(6px);padding:14px 0;margin-top:18px;display:flex;gap:14px;align-items:center;border-top:1px solid #dfe5f2}
	.uc-save .button-primary{border-radius:10px;padding:4px 22px;height:auto;font-size:14px}
	.uc-log{width:100%;border-collapse:collapse;background:#fff;border-radius:14px;overflow:hidden;border:1px solid #e2e8f4}
	.uc-log th,.uc-log td{padding:9px 12px;text-align:left;border-bottom:1px solid #eef2fa;font-size:13px}.uc-log th{background:#f4f7fd;color:#13296b}
	</style>
	<div class="wrap uc">
		<div class="uc-hero">
			<div>
				<h1>Catalog Counts</h1>
				<p>Type the number of ready products the app has for a business type (as it shows in "Add from Catalog", e.g. 1129). The site shows it rounded (1,100+) on that business page, the menu, Home and hub cards, Urdu pages and llms.txt. Leave a box empty to keep what the page already says.</p>
			</div>
			<div class="uc-stats">
				<div class="uc-stat"><b><?php echo (int) $with; ?></b><span>types showing a count</span></div>
				<div class="uc-stat"><b><?php echo esc_html( utpk_cat_total_show() ); ?></b><span>full catalog on site</span></div>
				<div class="uc-stat"><b><?php echo $last ? esc_html( wp_date( 'j M Y', $last ) ) : '—'; ?></b><span>last update</span></div>
			</div>
		</div>
		<?php if ( $saved > 0 ) : ?>
			<div class="uc-ok">Saved: <?php echo (int) $saved; ?> change<?php echo 1 === $saved ? '' : 's'; ?>. The page cache was cleared, the site shows the new counts now.</div>
		<?php elseif ( 0 === $saved ) : ?>
			<div class="uc-note">Nothing changed.</div>
		<?php endif; ?>
		<div class="uc-note"><strong>How it works:</strong> page code is not edited. The plugin swaps the old figure for the new one when a page is shown. A business type with no figure in its page yet (pill "Not on page") gets it in the menu, the hub card and llms.txt at once; its own page text gets a catalog line on its next page update.</div>

		<form method="post" action="<?php echo esc_url( admin_url( 'admin-post.php' ) ); ?>" id="uc-form">
			<input type="hidden" name="action" value="utpk_cat_save">
			<?php wp_nonce_field( 'utpk_cat_save' ); ?>
			<div class="uc-total">
				<div style="flex:1;min-width:240px"><h3>Full UpTrendPos catalog (all business types)</h3><p>Shown as "<?php echo esc_html( UTPK_CAT_TOTAL_BASE ); ?>" in pages today. Any shop can add products from it. Type the total from Super Admin; empty = keep.</p></div>
				<div class="uc-row"><input type="number" min="0" step="1" name="cat_total" data-fmt value="<?php echo ( (int) ( $o['total']['n'] ?? 0 ) ) ?: ''; ?>" placeholder="e.g. 39200"><span class="uc-prev">Site shows <b data-out><?php echo esc_html( utpk_cat_total_show() ); ?></b></span></div>
			</div>
			<div class="uc-bar">
				<input type="search" id="uc-q" placeholder="Search a business type…">
				<button type="button" class="uc-chip on" data-f="all">All</button>
				<button type="button" class="uc-chip" data-f="c">Updated</button>
				<button type="button" class="uc-chip" data-f="n">Not on page</button>
			</div>
			<?php foreach ( $by as $gid => $list ) : ?>
				<h2 class="uc-gh"><?php echo esc_html( $groups[ $gid ] ?? $gid ); ?></h2>
				<div class="uc-grid">
				<?php foreach ( $list as $r ) :
					$state = $r['n'] > 0 ? 'c' : ( '' === $r['page'] ? 'n' : 'p' );
					$pill  = array( 'c' => 'Updated', 'n' => 'Not on page', 'p' => 'Page value' )[ $state ];
					?>
					<div class="uc-card" data-s="<?php echo esc_attr( $state ); ?>" data-q="<?php echo esc_attr( strtolower( $r['name'] . ' ' . $r['slug'] ) ); ?>">
						<div class="uc-top">
							<span class="uc-av"><?php echo esc_html( mb_substr( $r['name'], 0, 1 ) ); ?></span>
							<div class="uc-nm"><a href="<?php echo esc_url( utpk_industry_url( $r['slug'] ) ); ?>" target="_blank" rel="noopener"><?php echo esc_html( $r['name'] ); ?></a><small><?php echo $r['live'] ? 'Page live' : 'Page not live yet'; ?> · in page: <?php echo '' !== $r['page'] ? esc_html( $r['page'] ) : 'no figure'; ?></small></div>
						</div>
						<div class="uc-row">
							<input type="number" min="0" step="1" name="cat[<?php echo esc_attr( $r['slug'] ); ?>]" data-fmt data-base="<?php echo esc_attr( $r['page'] ); ?>" value="<?php echo $r['n'] ?: ''; ?>" placeholder="<?php echo '' !== $r['page'] ? esc_attr( 'keep ' . $r['page'] ) : 'e.g. 1129'; ?>">
							<span class="uc-prev">Site shows <b data-out><?php echo '' !== $r['shown'] ? esc_html( $r['shown'] ) : '—'; ?></b></span>
						</div>
						<div class="uc-meta"><span class="uc-pill <?php echo esc_attr( $state ); ?>"><?php echo esc_html( $pill ); ?></span><span><?php echo $r['at'] ? esc_html( wp_date( 'j M Y, g:i a', $r['at'] ) . ( $r['by'] ? ' · ' . $r['by'] : '' ) ) : ''; ?></span></div>
					</div>
				<?php endforeach; ?>
				</div>
			<?php endforeach; ?>
			<div class="uc-save"><?php submit_button( 'Save counts', 'primary', 'submit', false ); ?><span id="uc-dirty" style="color:#5a6280">No changes yet.</span></div>
		</form>

		<h2>Change history</h2>
		<?php if ( empty( $o['log'] ) ) : ?>
			<p style="color:#5a6280">No changes saved yet.</p>
		<?php else : ?>
			<table class="uc-log"><thead><tr><th>When</th><th>Business type</th><th>Number</th><th>Site shows</th><th>By</th></tr></thead><tbody>
			<?php foreach ( array_slice( $o['log'], 0, 20 ) as $l ) :
				$nm = '_total' === $l['slug'] ? 'Full catalog' : ( utpk_cat_raw_types()[ $l['slug'] ]['name'] ?? $l['slug'] ); ?>
				<tr><td><?php echo esc_html( wp_date( 'j M Y, g:i a', (int) $l['at'] ) ); ?></td><td><?php echo esc_html( $nm ); ?></td><td><?php echo esc_html( ( $l['from'] ? number_format( (int) $l['from'] ) : '—' ) . ' → ' . ( $l['to'] ? number_format( (int) $l['to'] ) : 'empty' ) ); ?></td><td><?php echo esc_html( ( $l['shown_from'] ?: '—' ) . ' → ' . ( $l['shown_to'] ?: '—' ) ); ?></td><td><?php echo esc_html( $l['by'] ); ?></td></tr>
			<?php endforeach; ?>
			</tbody></table>
		<?php endif; ?>
		<p style="color:#7a809a;margin-top:14px">Site Kit <?php echo esc_html( UTPK_VERSION ); ?> · Also available to automation: GET / POST <code>/wp-json/utpk/v1/catalog</code>.</p>
	</div>
	<script>
	(function(){
		function fmt(n){n=parseInt(n,10);if(!n||n<=0)return '';var r=n>=10000?Math.floor(n/1000)*1000:n>=1000?Math.floor(n/100)*100:n>=100?Math.floor(n/10)*10:n;return r.toLocaleString('en-US')+'+';}
		var dirty=0,info=document.getElementById('uc-dirty');
		document.querySelectorAll('input[data-fmt]').forEach(function(i){
			var start=i.value,out=i.parentNode.querySelector('[data-out]'),card=i.closest('.uc-card');
			i.addEventListener('input',function(){
				var v=fmt(i.value);out.textContent=v||i.getAttribute('data-base')||'—';
				if(card){card.classList.toggle('is-dirty',i.value!==start);}
				dirty=document.querySelectorAll('.uc-card.is-dirty').length;info.textContent=dirty?dirty+' unsaved change'+(dirty>1?'s':''):'No changes yet.';
			});
		});
		var q=document.getElementById('uc-q'),f='all';
		function filter(){var t=q.value.trim().toLowerCase();document.querySelectorAll('.uc-card').forEach(function(c){var ok=(!t||c.dataset.q.indexOf(t)>-1)&&(f==='all'||c.dataset.s===f);c.style.display=ok?'':'none';});
			document.querySelectorAll('.uc-grid').forEach(function(g){var any=[].some.call(g.children,function(c){return c.style.display!=='none';});g.style.display=any?'':'none';g.previousElementSibling.style.display=any?'':'none';});}
		q.addEventListener('input',filter);
		document.querySelectorAll('.uc-chip').forEach(function(b){b.addEventListener('click',function(){document.querySelectorAll('.uc-chip').forEach(function(x){x.classList.remove('on');});b.classList.add('on');f=b.dataset.f;filter();});});
		window.addEventListener('beforeunload',function(e){if(dirty&&!window.ucSubmitting){e.preventDefault();e.returnValue='';}});
		document.getElementById('uc-form').addEventListener('submit',function(){window.ucSubmitting=1;});
	})();
	</script>
	<?php
}
