<?php
/**
 * 1.8.5 (5 Dec 2026): Instagram feed slider above the footer.
 *
 * Source A (automatic): official Instagram API with Instagram Login (graph.instagram.com).
 *   Token from the Meta app dashboard; refreshed every 7 days on its own; posts synced hourly
 *   (WP-Cron + lazy refresh) and every image saved locally as WebP, so pages never load
 *   Instagram scripts, cookies or expiring CDN links.
 * Source B (manual): pick images from the Media Library and paste the post links.
 * Source C (default, 1.8.6): username only. Official Instagram profile embed in a phone frame,
 *   loaded lazily when the visitor scrolls near it. No token, no setup; when a token is added the
 *   slider of real posts takes over automatically.
 */

if ( ! defined( 'ABSPATH' ) ) {
	exit;
}

const UTPK_IG_API = 'https://graph.instagram.com/v21.0/';

add_action( 'after_setup_theme', function () {
	add_image_size( 'utpk_ig', 440, 550, false ); // 1.9.5 Instagram strip card (keeps 4:5 or 1:1 shape)
} );

function utpk_ig_opt() {
	$o = get_option( 'utpk_ig', array() );
	return wp_parse_args( is_array( $o ) ? $o : array(), array(
		'on'      => 0,
		'mode'    => 'profile',
		'token'   => '',
		'feed'    => '', // 1.8.8 Behold JSON feed URL (https://feeds.behold.so/<id>)
		'tok_at'  => 0,
		'handle'  => 'uptrendpos',
		'account' => array(),
		'posts'   => array(),
		'manual'  => array(),
		'synced'  => 0,
		'error'   => '',
		'count'   => 12,
	) );
}

function utpk_ig_put( array $o ) {
	update_option( 'utpk_ig', $o, false );
}

function utpk_ig_dir() {
	$u = wp_upload_dir();
	return array( trailingslashit( $u['basedir'] ) . 'utpk/ig/', trailingslashit( $u['baseurl'] ) . 'utpk/ig/' );
}

/** Download one image and store a 600x600 WebP copy. Returns local URL or ''. */
function utpk_ig_store_img( $remote, $name ) {
	list( $dir, $url ) = utpk_ig_dir();
	wp_mkdir_p( $dir );
	$file = $dir . sanitize_file_name( $name ) . '.webp';
	if ( file_exists( $file ) && filesize( $file ) > 0 ) {
		return $url . basename( $file );
	}
	require_once ABSPATH . 'wp-admin/includes/file.php';
	$tmp = download_url( $remote, 20 );
	if ( is_wp_error( $tmp ) ) {
		return '';
	}
	$ed = wp_get_image_editor( $tmp );
	$ok = '';
	if ( ! is_wp_error( $ed ) ) {
		$ed->resize( 600, 750, true ); // 4:5, like Instagram posts
		$ed->set_quality( 82 );
		$r = $ed->save( $file, 'image/webp' );
		if ( ! is_wp_error( $r ) ) {
			$ok = $url . basename( $file );
		}
	}
	@unlink( $tmp ); // phpcs:ignore WordPress.PHP.NoSilencedErrors
	return $ok;
}

function utpk_ig_get( $path, $args ) {
	$r = wp_remote_get( add_query_arg( $args, UTPK_IG_API . $path ), array( 'timeout' => 20 ) );
	if ( is_wp_error( $r ) ) {
		return new WP_Error( 'ig_http', $r->get_error_message() );
	}
	$b = json_decode( wp_remote_retrieve_body( $r ), true );
	if ( ! is_array( $b ) || isset( $b['error'] ) ) {
		return new WP_Error( 'ig_api', is_array( $b ) && isset( $b['error']['message'] ) ? $b['error']['message'] : 'Instagram did not answer.' );
	}
	return $b;
}

/** Pull account + latest posts from Instagram; keeps the last good posts if anything fails. */
function utpk_ig_sync( $force = false ) {
	$o = utpk_ig_opt();
	if ( 'behold' === $o['mode'] ) {
		return utpk_ig_sync_behold( $force );
	}
	if ( 'api' !== $o['mode'] || '' === $o['token'] ) {
		return false;
	}
	if ( ! $force && time() - (int) $o['synced'] < HOUR_IN_SECONDS ) {
		return true;
	}
	// Long-lived tokens last 60 days; refresh weekly once the token is at least a day old.
	if ( time() - (int) $o['tok_at'] > 7 * DAY_IN_SECONDS ) {
		$r = wp_remote_get( add_query_arg( array( 'grant_type' => 'ig_refresh_token', 'access_token' => $o['token'] ), 'https://graph.instagram.com/refresh_access_token' ), array( 'timeout' => 20 ) );
		$b = is_wp_error( $r ) ? null : json_decode( wp_remote_retrieve_body( $r ), true );
		if ( is_array( $b ) && ! empty( $b['access_token'] ) ) {
			$o['token']  = $b['access_token'];
			$o['tok_at'] = time();
		}
	}
	$me = utpk_ig_get( 'me', array( 'fields' => 'user_id,username,profile_picture_url,media_count', 'access_token' => $o['token'] ) );
	if ( is_wp_error( $me ) ) {
		$o['error']  = $me->get_error_message();
		$o['synced'] = time();
		utpk_ig_put( $o );
		return false;
	}
	$o['handle']  = $me['username'] ?? $o['handle'];
	$o['account'] = array(
		'username' => $me['username'] ?? '',
		'count'    => (int) ( $me['media_count'] ?? 0 ),
		'pic'      => ! empty( $me['profile_picture_url'] ) ? utpk_ig_store_img( $me['profile_picture_url'], 'profile-' . gmdate( 'Ym' ) ) : ( $o['account']['pic'] ?? '' ),
	);
	$md = utpk_ig_get( 'me/media', array( 'fields' => 'id,caption,media_type,media_url,thumbnail_url,permalink,timestamp', 'limit' => max( 4, min( 20, (int) $o['count'] ) ), 'access_token' => $o['token'] ) );
	if ( is_wp_error( $md ) ) {
		$o['error']  = $md->get_error_message();
		$o['synced'] = time();
		utpk_ig_put( $o );
		return false;
	}
	$posts = array();
	foreach ( (array) ( $md['data'] ?? array() ) as $m ) {
		$src = 'VIDEO' === ( $m['media_type'] ?? '' ) ? ( $m['thumbnail_url'] ?? '' ) : ( $m['media_url'] ?? '' );
		if ( '' === $src || empty( $m['permalink'] ) ) {
			continue;
		}
		$img = utpk_ig_store_img( $src, 'ig-' . preg_replace( '/\D/', '', (string) $m['id'] ) );
		if ( '' === $img ) {
			continue;
		}
		$posts[] = array(
			'id'   => (string) $m['id'],
			'link' => esc_url_raw( $m['permalink'] ),
			'cap'  => wp_strip_all_tags( (string) ( $m['caption'] ?? '' ) ),
			'type' => (string) ( $m['media_type'] ?? 'IMAGE' ),
			'ts'   => strtotime( (string) ( $m['timestamp'] ?? '' ) ) ?: time(),
			'img'  => $img,
		);
	}
	if ( $posts ) {
		$o['posts'] = $posts;
		// Remove cached images that are no longer in the feed.
		list( $dir ) = utpk_ig_dir();
		$keep = array_map( function ( $p ) { return basename( $p['img'] ); }, $posts );
		foreach ( (array) glob( $dir . 'ig-*.webp' ) as $f ) {
			if ( ! in_array( basename( $f ), $keep, true ) ) {
				@unlink( $f ); // phpcs:ignore WordPress.PHP.NoSilencedErrors
			}
		}
	}
	$o['error']  = '';
	$o['synced'] = time();
	utpk_ig_put( $o );
	if ( function_exists( 'utpk_purge_caches' ) ) {
		utpk_purge_caches();
	}
	return true;
}

/**
 * 1.8.8: Behold JSON feed. Behold keeps the Instagram login; we read its feed URL
 * (free plan: 1,200 requests a month, posts refresh daily), so we pull at most every 6 hours
 * and store images locally (page views never touch Behold).
 */
function utpk_ig_sync_behold( $force = false ) {
	$o = utpk_ig_opt();
	if ( ! preg_match( '#^https://feeds\.behold\.so/[A-Za-z0-9_-]+$#', (string) $o['feed'] ) ) {
		return false;
	}
	if ( ! $force && time() - (int) $o['synced'] < 6 * HOUR_IN_SECONDS ) {
		return true;
	}
	$r = wp_remote_get( $o['feed'], array( 'timeout' => 25 ) );
	$b = is_wp_error( $r ) ? null : json_decode( wp_remote_retrieve_body( $r ), true );
	$o['synced'] = time();
	if ( ! is_array( $b ) || empty( $b['posts'] ) ) {
		$o['error'] = is_wp_error( $r ) ? $r->get_error_message() : 'Feed answered ' . wp_remote_retrieve_response_code( $r ) . ' with no posts.';
		utpk_ig_put( $o );
		return false;
	}
	if ( ! empty( $b['username'] ) ) {
		$o['handle'] = sanitize_user( $b['username'], true );
	}
	if ( ! empty( $b['profilePictureUrl'] ) ) {
		$o['account']['pic'] = utpk_ig_store_img( $b['profilePictureUrl'], 'profile-' . gmdate( 'Ym' ) );
	}
	$posts = array();
	foreach ( array_slice( (array) $b['posts'], 0, max( 4, min( 20, (int) $o['count'] ) ) ) as $m ) {
		$src = $m['sizes']['medium']['mediaUrl'] ?? ( $m['sizes']['large']['mediaUrl'] ?? ( $m['thumbnailUrl'] ?? ( $m['mediaUrl'] ?? '' ) ) );
		if ( '' === (string) $src || empty( $m['permalink'] ) ) {
			continue;
		}
		$img = utpk_ig_store_img( $src, 'ig-' . preg_replace( '/\D/', '', (string) $m['id'] ) );
		if ( '' === $img ) {
			continue;
		}
		$posts[] = array(
			'id'   => (string) $m['id'],
			'link' => esc_url_raw( $m['permalink'] ),
			'cap'  => wp_strip_all_tags( (string) ( $m['prunedCaption'] ?? ( $m['caption'] ?? '' ) ) ),
			'type' => ! empty( $m['isReel'] ) || 'VIDEO' === ( $m['mediaType'] ?? '' ) ? 'VIDEO' : (string) ( $m['mediaType'] ?? 'IMAGE' ),
			'ts'   => strtotime( (string) ( $m['timestamp'] ?? '' ) ) ?: time(),
			'img'  => $img,
		);
	}
	if ( $posts ) {
		$o['posts'] = $posts;
		list( $dir ) = utpk_ig_dir();
		$keep = array_map( function ( $x ) { return basename( $x['img'] ); }, $posts );
		foreach ( (array) glob( $dir . 'ig-*.webp' ) as $f ) {
			if ( ! in_array( basename( $f ), $keep, true ) ) {
				@unlink( $f ); // phpcs:ignore WordPress.PHP.NoSilencedErrors
			}
		}
		$o['error'] = '';
	}
	utpk_ig_put( $o );
	if ( function_exists( 'utpk_purge_caches' ) ) {
		utpk_purge_caches();
	}
	return (bool) $posts;
}

add_action( 'utpk_ig_cron', function () {
	utpk_ig_sync();
} );
add_action( 'init', function () {
	if ( ! wp_next_scheduled( 'utpk_ig_cron' ) ) {
		wp_schedule_event( time() + 300, 'hourly', 'utpk_ig_cron' );
	}
} );

/** 1.9.4: language of the page being shown ('en' / 'ur'); null in admin and REST (show every post). */
function utpk_ig_lang() {
	if ( is_admin() || ( defined( 'REST_REQUEST' ) && REST_REQUEST ) ) {
		return null;
	}
	return function_exists( 'utpk_is_ur' ) && utpk_is_ur() ? 'ur' : 'en';
}

function utpk_ig_clean_lang( $v ) {
	return in_array( $v, array( 'en', 'ur' ), true ) ? $v : 'all';
}

/** Posts to show (API or manual), newest first. */
function utpk_ig_items() {
	$o = utpk_ig_opt();
	if ( 'manual' === $o['mode'] ) {
		$out  = array();
		$lang = utpk_ig_lang();
		foreach ( (array) $o['manual'] as $m ) {
			$ml = in_array( $m['lang'] ?? 'all', array( 'en', 'ur' ), true ) ? $m['lang'] : 'all';
			if ( null !== $lang && 'all' !== $ml && $ml !== $lang ) {
				continue; // 1.9.4: English images on English pages, Urdu images on Urdu pages
			}
			$att = (int) ( $m['att'] ?? 0 );
			$img = $att ? wp_get_attachment_image_url( $att, 'utpk_ig' ) : ''; // 1.9.5 card size (440 px)
			if ( $img && ! empty( $m['link'] ) ) {
				$md    = wp_get_attachment_metadata( $att );
				$out[] = array(
					'link' => $m['link'],
					'cap'  => (string) ( $m['cap'] ?? '' ),
					'type' => ! empty( $m['reel'] ) ? 'VIDEO' : 'IMAGE',
					'ts'   => 0,
					'img'  => $img,
					'full' => (string) wp_get_attachment_url( $att ),
					'w'    => (int) ( $md['width'] ?? 600 ),
					'h'    => (int) ( $md['height'] ?? 750 ),
					'row'  => 2 === (int) ( $m['row'] ?? 1 ) ? 2 : 1,
				);
			}
		}
		return array_slice( $out, 0, 90 );
	}
	return array_slice( (array) $o['posts'], 0, max( 4, min( 20, (int) $o['count'] ) ) ); // api + behold
}

/* ---------- front ---------- */

function utpk_ig_html() {
	$o = utpk_ig_opt();
	if ( empty( $o['on'] ) ) {
		return '';
	}
	if ( ( ( 'api' === $o['mode'] && '' !== $o['token'] ) || ( 'behold' === $o['mode'] && '' !== $o['feed'] ) ) && time() - (int) $o['synced'] > 6 * HOUR_IN_SECONDS && ! wp_next_scheduled( 'utpk_ig_now' ) ) {
		wp_schedule_single_event( time() + 5, 'utpk_ig_now' ); // WP-Cron may not run on its own on this host
	}
	$items  = 'profile' === $o['mode'] ? array() : utpk_ig_items();
	$handle = $o['handle'] ?: 'uptrendpos';
	if ( ! $items ) {
		return ''; // 1.8.7: show nothing rather than an empty box
	}
	$prof = 'https://www.instagram.com/' . rawurlencode( $handle ) . '/';
	$pic  = $o['account']['pic'] ?? '';
	if ( '' === $pic && get_site_icon_url( 120 ) ) {
		$pic = get_site_icon_url( 120 );
	}
	$ig   = '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="12" cy="12" r="4" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="17.5" cy="6.5" r="1.2" fill="currentColor"/></svg>';
	$reel = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5.5v13l10.5-6.5z" fill="currentColor"/></svg>';
	$zoom = '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="6.5" fill="none" stroke="currentColor" stroke-width="2.2"/><path d="m16 16 4.5 4.5M8.5 11h5M11 8.5v5" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/></svg>';
	$arw  = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 17 17 7M9 7h8v8" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>';

	/*
	 * 1.9.5: two rows moving in opposite directions. Row 1 = posts and ads, row 2 = "one post for every business".
	 * API / feed posts have no row, so they are split evenly. Every card keeps its own shape (4:5 or 1:1).
	 * A tap opens the picture large (lightbox in utp.js); without JavaScript the card opens Instagram.
	 */
	$rows = array( 1 => array(), 2 => array() );
	$has2 = false;
	foreach ( $items as $p ) {
		if ( 2 === (int) ( $p['row'] ?? 1 ) ) {
			$has2 = true;
		}
	}
	foreach ( array_values( $items ) as $i => $p ) {
		$r = $has2 ? ( 2 === (int) ( $p['row'] ?? 1 ) ? 2 : 1 ) : ( 'manual' !== $o['mode'] && count( $items ) > 9 ? 1 + $i % 2 : 1 ); // 1.9.6 manual posts: one row unless a post is set to row 2
		$rows[ $r ][] = $p;
	}
	$rows = array_values( array_filter( $rows ) );
	$idx  = 0;
	$card = function ( $p, $n, $first ) use ( $ig, $reel, $zoom ) {
		$cap = trim( preg_replace( '/\s+/', ' ', (string) $p['cap'] ) );
		$alt = '' !== $cap ? $cap : 'UpTrendPos post on Instagram';
		$w   = max( 1, (int) ( $p['w'] ?? 600 ) );
		$h   = max( 1, (int) ( $p['h'] ?? 750 ) );
		return '<a class="igm-card" style="--ar:' . esc_attr( round( $w / $h, 3 ) ) . '" href="' . esc_url( $p['link'] ) . '" target="_blank" rel="noopener" data-n="' . (int) $n . '" data-full="' . esc_url( $p['full'] ?? $p['img'] ) . '"' . ( $first ? ' data-track="instagram_post"' : ' tabindex="-1"' ) . '>'
			. '<img src="' . esc_url( $p['img'] ) . '" width="' . $w . '" height="' . $h . '" alt="' . esc_attr( $alt ) . '" loading="lazy" decoding="async">'
			. ( 'VIDEO' === ( $p['type'] ?? '' ) ? '<span class="igm-badge">' . $reel . '</span>' : '' )
			. '<span class="igm-ov"><span class="igm-ov-i">' . $zoom . '</span></span></a>';
	};
	$strips = '';
	foreach ( $rows as $r => $list ) {
		$base = array();
		foreach ( $list as $p ) {
			$base[] = array( $p, $idx++ );
		}
		$fill = $base;
		while ( count( $fill ) < 8 ) { // short lists still fill a wide screen without gaps
			$fill = array_merge( $fill, $base );
		}
		$one = '';
		$dup = '';
		foreach ( $fill as $k => $pn ) {
			$one .= $card( $pn[0], $pn[1], $k < count( $base ) );
			$dup .= $card( $pn[0], $pn[1], false );
		}
		$dur     = max( 40, (int) round( count( $fill ) * ( $r ? 6.5 : 5.5 ) ) ); // seconds per loop; row 2 a little slower
		$strips .= '<div class="igm-strip' . ( $r ? ' is-rev' : '' ) . '" style="--igm-dur:' . $dur . 's"><div class="igm-track">' . $one . '<span class="igm-dup" aria-hidden="true">' . $dup . '</span></div></div>';
	}

	$h  = '<section class="utp-igm is-v2" id="utp-igm" aria-label="UpTrendPos on Instagram" data-l-open="Open on Instagram" data-l-follow="Follow on Instagram" data-l-wa="Ask on WhatsApp" data-l-close="Close" data-l-prev="Previous" data-l-next="Next" data-wa="https://wa.me/923192223292">';
	$h .= '<span class="igm-glow g1" aria-hidden="true"></span><span class="igm-glow g2" aria-hidden="true"></span><div class="igm-wrap"><div class="igm-head">';
	$h .= '<a class="igm-prof" href="' . esc_url( $prof ) . '" target="_blank" rel="noopener" data-track="instagram_profile" aria-label="@' . esc_attr( $handle ) . ' on Instagram"><span class="igm-ring">'
		. ( $pic ? '<img src="' . esc_url( $pic ) . '" width="64" height="64" alt="UpTrendPos" loading="lazy" decoding="async">' : '<span class="igm-mono">U</span>' )
		. '</span></a>';
	$h .= '<div class="igm-copy"><p class="igm-kick"><span class="igm-kick-i">' . $ig . '</span>@' . esc_html( $handle ) . '</p>'
		. '<p class="igm-title">See UpTrendPos in action</p>'
		. '<p class="igm-sub">New features, shop setups and a post for every business. Tap any post to see it big.</p></div>';
	$h .= '<a class="igm-follow" href="' . esc_url( $prof ) . '" target="_blank" rel="noopener" data-track="instagram_follow">' . $ig . '<span>Follow on Instagram</span>' . $arw . '</a></div></div>';
	$h .= '<div class="igm-rows">' . $strips . '</div></section>';
	if ( function_exists( 'utpk_is_ur' ) && utpk_is_ur() && function_exists( 'utpk_ur_tr' ) ) {
		$h = utpk_ur_tr( $h );
	}
	return $h;
}

/** Username-only layout: our panel + the official Instagram profile embed inside a phone frame. */
function utpk_ig_profile_html( $handle ) {
	$prof = 'https://www.instagram.com/' . rawurlencode( $handle ) . '/';
	$ig   = '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="12" cy="12" r="4" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="17.5" cy="6.5" r="1.2" fill="currentColor"/></svg>';
	$ck   = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20 6 9 17l-5-5" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>';
	$h  = '<section class="utp-ig is-profile" aria-label="UpTrendPos on Instagram"><div class="ig-wrap ig-split">';
	$h .= '<div class="ig-panel"><p class="ig-kick">Follow us</p><h2>See UpTrendPos on Instagram</h2><p class="ig-sub">New features, shop setups and tips from our team.</p>';
	$h .= '<ul class="ig-points"><li><span>' . $ck . '</span>New features as soon as they go live</li><li><span>' . $ck . '</span>Real shop setups and short videos</li><li><span>' . $ck . '</span>Tips in Urdu and English</li></ul>';
	$h .= '<div class="ig-side"><a class="ig-prof" href="' . esc_url( $prof ) . '" target="_blank" rel="noopener" data-track="instagram_profile"><span class="ig-ring">' . ( get_site_icon_url( 120 ) ? '<img src="' . esc_url( get_site_icon_url( 120 ) ) . '" width="52" height="52" alt="UpTrendPos" loading="lazy" decoding="async">' : '<span class="ig-mono">U</span>' ) . '</span><span class="ig-who"><strong>@' . esc_html( $handle ) . '</strong><small>Instagram</small></span></a>'
		. '<a class="ig-follow" href="' . esc_url( $prof ) . '" target="_blank" rel="noopener" data-track="instagram_follow">' . $ig . '<span>Follow</span></a></div></div>';
	$h .= '<div class="ig-phone-wrap"><div class="ig-glow"></div><div class="ig-phone"><span class="ig-notch"></span>'
		. '<iframe class="ig-frame" src="about:blank" data-src="' . esc_url( $prof . 'embed/' ) . '" title="UpTrendPos latest Instagram posts" loading="lazy" referrerpolicy="strict-origin-when-cross-origin" scrolling="yes"></iframe>'
		. '<a class="ig-open" href="' . esc_url( $prof ) . '" target="_blank" rel="noopener">See all posts on Instagram</a></div></div>';
	$h .= '</div></section>';
	if ( function_exists( 'utpk_is_ur' ) && utpk_is_ur() && function_exists( 'utpk_ur_tr' ) ) {
		$h = utpk_ur_tr( $h );
	}
	return $h;
}

add_action( 'utpk_ig_now', function () {
	utpk_ig_sync();
} );

/* ---------- REST (automation) ---------- */

add_action( 'rest_api_init', function () {
	register_rest_route( 'utpk/v1', '/instagram', array(
		array( 'methods' => 'GET', 'permission_callback' => 'utpk_api_can', 'callback' => function () {
			$o = utpk_ig_opt();
			return array( 'on' => (int) $o['on'], 'mode' => $o['mode'], 'handle' => $o['handle'], 'has_token' => '' !== $o['token'], 'token_age_days' => $o['tok_at'] ? floor( ( time() - $o['tok_at'] ) / DAY_IN_SECONDS ) : null, 'synced' => $o['synced'], 'error' => $o['error'], 'posts' => count( utpk_ig_items() ), 'manual' => $o['manual'] );
		} ),
		array( 'methods' => 'POST', 'permission_callback' => 'utpk_api_can', 'callback' => function ( WP_REST_Request $r ) {
			$o = utpk_ig_opt();
			if ( null !== $r->get_param( 'on' ) ) {
				$o['on'] = $r->get_param( 'on' ) ? 1 : 0;
			}
			if ( $r->get_param( 'feed' ) && preg_match( '#^https://feeds\.behold\.so/[A-Za-z0-9_-]+$#', (string) $r->get_param( 'feed' ) ) ) {
				$o['feed']   = (string) $r->get_param( 'feed' );
				$o['mode']   = 'behold';
				$o['synced'] = 0;
			}
			if ( in_array( $r->get_param( 'mode' ), array( 'profile', 'api', 'manual', 'behold' ), true ) ) {
				$o['mode'] = $r->get_param( 'mode' );
			}
			if ( is_array( $r->get_param( 'manual' ) ) ) {
				$man = array();
				foreach ( $r->get_param( 'manual' ) as $m ) {
					$a = absint( $m['att'] ?? 0 );
					$l = esc_url_raw( (string) ( $m['link'] ?? '' ) );
					if ( $a && $l && preg_match( '#^https://(www\.)?instagram\.com/#', $l ) ) {
						$man[] = array( 'att' => $a, 'file' => basename( (string) get_attached_file( $a ) ), 'link' => $l, 'cap' => sanitize_text_field( (string) ( $m['cap'] ?? '' ) ), 'reel' => ! empty( $m['reel'] ), 'lang' => utpk_ig_clean_lang( $m['lang'] ?? '' ), 'row' => 2 === (int) ( $m['row'] ?? 1 ) ? 2 : 1 );
					}
				}
				$o['manual'] = $man;
			}
			if ( $r->get_param( 'handle' ) ) {
				$o['handle'] = ltrim( sanitize_user( (string) $r->get_param( 'handle' ), true ), '@' );
			}
			utpk_ig_put( $o );
			$ok = $r->get_param( 'sync' ) ? utpk_ig_sync( true ) : null;
			if ( function_exists( 'utpk_purge_caches' ) ) {
				utpk_purge_caches();
			}
			$o = utpk_ig_opt();
			return array( 'on' => (int) $o['on'], 'synced_ok' => $ok, 'error' => $o['error'], 'posts' => count( utpk_ig_items() ) );
		} ),
	) );
} );

/* ---------- admin ---------- */

add_action( 'admin_menu', function () {
	add_submenu_page( 'utpk-seo', 'Instagram Feed', 'Instagram Feed', 'manage_options', 'utpk-instagram', 'utpk_ig_screen' );
}, 21 );

add_action( 'admin_post_utpk_ig_save', function () {
	if ( ! current_user_can( 'manage_options' ) ) {
		wp_die( 'Not allowed.' );
	}
	check_admin_referer( 'utpk_ig_save' );
	$o          = utpk_ig_opt();
	$o['on']    = empty( $_POST['ig_on'] ) ? 0 : 1;
	$o['mode']  = isset( $_POST['ig_mode'] ) && in_array( $_POST['ig_mode'], array( 'manual', 'api', 'profile', 'behold' ), true ) ? sanitize_key( $_POST['ig_mode'] ) : 'profile';
	$o['count'] = isset( $_POST['ig_count'] ) ? max( 4, min( 20, absint( $_POST['ig_count'] ) ) ) : 12; // API / feed only
	$h          = isset( $_POST['ig_handle'] ) ? sanitize_user( wp_unslash( $_POST['ig_handle'] ), true ) : '';
	if ( '' !== $h ) {
		$o['handle'] = ltrim( $h, '@' );
	}
	$tok = isset( $_POST['ig_token'] ) ? trim( sanitize_text_field( wp_unslash( $_POST['ig_token'] ) ) ) : '';
	if ( '' !== $tok && false === strpos( $tok, '•' ) ) {
		$o['token']  = $tok;
		$o['tok_at'] = time();
		$o['synced'] = 0;
	}
	$feed = isset( $_POST['ig_feed'] ) ? trim( esc_url_raw( wp_unslash( $_POST['ig_feed'] ) ) ) : '';
	if ( '' !== $feed && preg_match( '#^https://feeds\.behold\.so/[A-Za-z0-9_-]+$#', $feed ) && $feed !== $o['feed'] ) {
		$o['feed']   = $feed;
		$o['synced'] = 0;
	}
	if ( ! empty( $_POST['ig_forget'] ) ) {
		$o['token'] = '';
		$o['posts'] = array();
	}
	$man = array();
	$att = isset( $_POST['ig_m_att'] ) ? (array) wp_unslash( $_POST['ig_m_att'] ) : array(); // phpcs:ignore WordPress.Security.ValidatedSanitizedInput
	foreach ( $att as $i => $a ) {
		$a    = absint( $a );
		$link = esc_url_raw( wp_unslash( $_POST['ig_m_link'][ $i ] ?? '' ) ); // phpcs:ignore WordPress.Security.ValidatedSanitizedInput
		if ( $a && $link && preg_match( '#^https://(www\.)?instagram\.com/#', $link ) ) {
			$man[] = array( 'att' => $a, 'file' => basename( (string) get_attached_file( $a ) ), 'link' => $link, 'cap' => sanitize_text_field( wp_unslash( $_POST['ig_m_cap'][ $i ] ?? '' ) ), 'reel' => ! empty( $_POST['ig_m_reel'][ $i ] ), 'lang' => utpk_ig_clean_lang( sanitize_key( wp_unslash( $_POST['ig_m_lang'][ $i ] ?? '' ) ) ), 'row' => 2 === absint( $_POST['ig_m_row'][ $i ] ?? 1 ) ? 2 : 1 ); // phpcs:ignore WordPress.Security.ValidatedSanitizedInput
		}
	}
	$o['manual'] = $man;
	utpk_ig_put( $o );
	$msg = 'saved';
	if ( ( ( 'api' === $o['mode'] && '' !== $o['token'] ) || ( 'behold' === $o['mode'] && '' !== $o['feed'] ) ) && ( ! empty( $_POST['ig_sync'] ) || 0 === (int) $o['synced'] ) ) {
		$msg = utpk_ig_sync( true ) ? 'synced' : 'error';
	}
	if ( function_exists( 'utpk_purge_caches' ) ) {
		utpk_purge_caches();
	}
	wp_safe_redirect( admin_url( 'admin.php?page=utpk-instagram&m=' . $msg ) );
	exit;
} );

function utpk_ig_screen() {
	$o     = utpk_ig_opt();
	$items = utpk_ig_items();
	$m     = isset( $_GET['m'] ) ? sanitize_key( $_GET['m'] ) : ''; // phpcs:ignore WordPress.Security.NonceVerification
	wp_enqueue_media();
	$tok = '' !== $o['token'] ? substr( $o['token'], 0, 6 ) . str_repeat( '•', 18 ) . substr( $o['token'], -4 ) : '';
	?>
	<style>
	.ui{max-width:1100px;margin:18px 20px 40px 0;font-size:14px;color:#14203d}.ui *{box-sizing:border-box}
	.ui-hero{border-radius:18px;padding:26px 28px;color:#fff;display:flex;justify-content:space-between;gap:20px;flex-wrap:wrap;align-items:center;background:linear-gradient(120deg,#13286a 0%,#3b2a8f 55%,#c1358a 85%,#f58529 100%)}
	.ui-hero h1{color:#fff;margin:0 0 6px;font-size:26px}.ui-hero p{margin:0;color:#f1e9ff;max-width:640px;line-height:1.55}
	.ui-st{display:flex;gap:10px;flex-wrap:wrap}.ui-st div{background:rgba(255,255,255,.14);border:1px solid rgba(255,255,255,.22);border-radius:14px;padding:10px 14px;min-width:110px}.ui-st b{display:block;font-size:20px;color:#FFD21F}.ui-st span{font-size:12px}
	.ui-msg{margin:16px 0;border-radius:12px;padding:12px 16px;font-weight:600}.ui-msg.ok{background:#e7f6ec;border:1px solid #9bd7ae;color:#11632f}.ui-msg.err{background:#fdeee3;border:1px solid #f3b38a;color:#9a3d0c}
	.ui-card{background:#fff;border:1px solid #e2e8f4;border-radius:16px;padding:18px 20px;margin:14px 0}
	.ui-card h2{margin:0 0 4px;font-size:16px}.ui-card>p{margin:0 0 12px;color:#5a6280}
	.ui-row{display:flex;gap:14px;align-items:center;flex-wrap:wrap;margin:10px 0}
	.ui-row label{font-weight:600;min-width:150px}
	.ui input[type=text],.ui input[type=url],.ui input[type=number],.ui input[type=password]{border-radius:10px;border:1px solid #cfd8ea;padding:8px 12px;min-width:280px}
	.ui-sw{position:relative;width:46px;height:26px;display:inline-block}.ui-sw input{opacity:0;width:0;height:0}.ui-sw span{position:absolute;inset:0;background:#cfd8ea;border-radius:20px;transition:.2s;cursor:pointer}.ui-sw span:before{content:"";position:absolute;width:20px;height:20px;left:3px;top:3px;background:#fff;border-radius:50%;transition:.2s}.ui-sw input:checked+span{background:#1ba548}.ui-sw input:checked+span:before{transform:translateX(20px)}
	.ui-tabs{display:flex;gap:8px}.ui-tabs label{border:1px solid #cfd8ea;border-radius:20px;padding:7px 16px;cursor:pointer;font-weight:600;min-width:0}.ui-tabs input{display:none}.ui-tabs input:checked+span{color:#1f63e0}
	.ui-steps{margin:8px 0 0 18px;line-height:1.75;color:#33405f}
	.ui-man{display:grid;gap:10px}.ui-mr{display:grid;grid-template-columns:84px 1fr 1fr auto auto auto auto;gap:10px;align-items:center;background:#f6f8fd;border:1px solid #e2e8f4;border-radius:12px;padding:8px}
	.ui-mr img{width:84px;height:84px;object-fit:cover;border-radius:10px;background:#e2e8f4;display:block}
	.ui-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(120px,1fr));gap:8px}.ui-grid img{width:100%;aspect-ratio:1;object-fit:cover;border-radius:10px;display:block}
	.ui-save{position:sticky;bottom:0;background:rgba(240,240,241,.95);padding:14px 0;display:flex;gap:12px;align-items:center}
	.ui .button-primary{border-radius:10px;padding:4px 22px;height:auto}
	</style>
	<div class="wrap ui">
		<div class="ui-hero"><div><h1>Instagram Feed</h1><p>Your latest Instagram posts in a slider above the footer, on every page. Images are saved on your site as WebP, so pages stay fast and no Instagram script or cookie loads.</p></div>
			<div class="ui-st"><div><b><?php echo $o['on'] ? 'On' : 'Off'; ?></b><span>widget</span></div><div><b><?php echo count( $items ); ?></b><span>posts ready</span></div><div><b><?php echo $o['synced'] ? esc_html( human_time_diff( (int) $o['synced'] ) ) : '—'; ?></b><span>since last sync</span></div></div></div>
		<?php if ( 'synced' === $m ) : ?><div class="ui-msg ok">Saved and synced: <?php echo count( $items ); ?> posts from @<?php echo esc_html( $o['handle'] ); ?>.</div>
		<?php elseif ( 'saved' === $m ) : ?><div class="ui-msg ok">Saved. Cache cleared.</div>
		<?php elseif ( 'error' === $m || '' !== $o['error'] ) : ?><div class="ui-msg err">Instagram said: <?php echo esc_html( $o['error'] ?: 'unknown error' ); ?>. The last good posts stay on the site.</div><?php endif; ?>
		<form method="post" action="<?php echo esc_url( admin_url( 'admin-post.php' ) ); ?>">
			<input type="hidden" name="action" value="utpk_ig_save"><?php wp_nonce_field( 'utpk_ig_save' ); ?>
			<div class="ui-card"><h2>Show the widget</h2><p>"Username only" needs nothing else: it shows Instagram's own live profile view (latest posts) in a phone frame. For the post slider, connect the API below; it takes over on its own.</p>
				<div class="ui-row"><label>Show above the footer</label><span class="ui-sw"><input type="checkbox" name="ig_on" value="1" id="ig_on" <?php checked( $o['on'] ); ?>><span onclick="document.getElementById('ig_on').click()"></span></span></div>
				<div class="ui-row"><label>Instagram username</label><input type="text" name="ig_handle" value="<?php echo esc_attr( $o['handle'] ); ?>" placeholder="uptrendpos"></div>
				<div class="ui-row"><label>Posts in the slider</label><input type="number" name="ig_count" min="4" max="20" value="<?php echo (int) $o['count']; ?>" style="min-width:90px"></div>
				<div class="ui-row"><label>Where posts come from</label> <span class="ui-tabs"><label><input type="radio" name="ig_mode" value="behold" <?php checked( $o['mode'], 'behold' ); ?>><span>Instagram feed link (easiest)</span></label><label><input type="radio" name="ig_mode" value="api" <?php checked( $o['mode'], 'api' ); ?>><span>Automatic (Instagram API)</span></label><label><input type="radio" name="ig_mode" value="manual" <?php checked( $o['mode'], 'manual' ); ?>><span>Manual (pick images)</span></label></span></div>
			</div>
			<div class="ui-card"><h2>Easiest: Instagram feed link</h2><p>Instagram does not let any website read posts without one login. Behold (free) keeps that login for you: open behold.so, sign in with the @uptrendpos Instagram account, create a JSON feed, copy its link (https://feeds.behold.so/…) and paste it here. Posts then come on their own.</p>
				<div class="ui-row"><label>Feed link</label><input type="url" name="ig_feed" value="<?php echo esc_attr( $o['feed'] ); ?>" placeholder="https://feeds.behold.so/…" style="min-width:420px"></div>
			</div>
			<div class="ui-card"><h2>Advanced: Instagram API token</h2><p>Needs a Business or Creator Instagram account. One-time setup, then new posts appear on their own (checked every hour; the token renews itself).</p>
				<ol class="ui-steps">
					<li>Instagram app: Settings &gt; Account type and tools &gt; switch to <strong>Professional (Business)</strong>.</li>
					<li>Open <strong>developers.facebook.com</strong> &gt; My Apps &gt; Create app &gt; type <strong>Business</strong>.</li>
					<li>Add the product <strong>Instagram</strong> &gt; "API setup with Instagram login".</li>
					<li>Under "Generate access tokens", add the account @<?php echo esc_html( $o['handle'] ); ?>, log in, then <strong>Generate token</strong> and copy it.</li>
					<li>Paste it below and press Save. Done.</li>
				</ol>
				<div class="ui-row"><label>Access token</label><input type="password" name="ig_token" value="<?php echo esc_attr( $tok ); ?>" placeholder="IGAA…" autocomplete="off" style="min-width:420px"></div>
				<div class="ui-row"><label></label><label style="min-width:0;font-weight:400"><input type="checkbox" name="ig_sync" value="1"> Sync now on save</label><?php if ( '' !== $o['token'] ) : ?><label style="min-width:0;font-weight:400;color:#9a3d0c"><input type="checkbox" name="ig_forget" value="1"> Disconnect (remove token and posts)</label><?php endif; ?></div>
				<?php if ( $o['tok_at'] ) : ?><p style="color:#5a6280;margin:6px 0 0">Token saved <?php echo esc_html( human_time_diff( (int) $o['tok_at'] ) ); ?> ago · renews itself every 7 days.</p><?php endif; ?>
			</div>
			<div class="ui-card"><h2>Manual posts</h2><p>Use this until the API is connected: pick the post image from the Media Library and paste its Instagram link. "Show on" keeps English images on English pages and Urdu images on Urdu pages.</p>
				<div class="ui-man" id="ui-man">
				<?php
				$rows = $o['manual'] ? $o['manual'] : array( array( 'att' => 0, 'link' => '', 'cap' => '', 'reel' => false ) );
				foreach ( $rows as $r ) :
					$src = $r['att'] ? wp_get_attachment_image_url( (int) $r['att'], 'thumbnail' ) : '';
					?>
					<div class="ui-mr"><img src="<?php echo esc_url( $src ); ?>" alt=""><input type="hidden" name="ig_m_att[]" value="<?php echo (int) $r['att']; ?>"><input type="url" name="ig_m_link[]" value="<?php echo esc_attr( $r['link'] ); ?>" placeholder="https://www.instagram.com/p/…"><input type="text" name="ig_m_cap[]" value="<?php echo esc_attr( $r['cap'] ); ?>" placeholder="Short caption (optional)"><select name="ig_m_lang[]" title="Show on"><?php $rl = utpk_ig_clean_lang( $r['lang'] ?? '' ); foreach ( array( 'all' => 'All pages', 'en' => 'English pages', 'ur' => 'Urdu pages' ) as $lk => $ln ) : ?><option value="<?php echo esc_attr( $lk ); ?>" <?php selected( $rl, $lk ); ?>><?php echo esc_html( $ln ); ?></option><?php endforeach; ?></select><select name="ig_m_row[]" title="Row"><option value="1" <?php selected( (int) ( $r['row'] ?? 1 ), 1 ); ?>>Row 1: posts</option><option value="2" <?php selected( (int) ( $r['row'] ?? 1 ), 2 ); ?>>Row 2: every business</option></select><label style="min-width:0;font-weight:400"><input type="checkbox" name="ig_m_reel[]" value="1" <?php checked( ! empty( $r['reel'] ) ); ?>> Reel</label><span><button type="button" class="button ui-pick">Image</button> <button type="button" class="button-link ui-del">Remove</button></span></div>
				<?php endforeach; ?>
				</div>
				<p><button type="button" class="button" id="ui-add">+ Add post</button></p>
			</div>
			<?php if ( $items ) : ?>
			<div class="ui-card"><h2>Preview (what the slider shows)</h2><div class="ui-grid"><?php foreach ( $items as $p ) : ?><a href="<?php echo esc_url( $p['link'] ); ?>" target="_blank" rel="noopener"><img src="<?php echo esc_url( $p['img'] ); ?>" alt=""></a><?php endforeach; ?></div></div>
			<?php endif; ?>
			<div class="ui-save"><?php submit_button( 'Save', 'primary', 'submit', false ); ?><span style="color:#5a6280">Site Kit <?php echo esc_html( UTPK_VERSION ); ?> · REST: <code>/wp-json/utpk/v1/instagram</code></span></div>
		</form>
	</div>
	<script>
	(function($){
		var box=$('#ui-man');
		$('#ui-add').on('click',function(){var r=box.children().first().clone();r.find('input[type=url],input[type=text]').val('');r.find('input[type=hidden]').val('0');r.find('input[type=checkbox]').prop('checked',false);r.find('img').attr('src','');box.append(r);});
		box.on('click','.ui-del',function(){if(box.children().length>1){$(this).closest('.ui-mr').remove();}else{var r=$(this).closest('.ui-mr');r.find('input').val('');r.find('img').attr('src','');}});
		box.on('click','.ui-pick',function(){var row=$(this).closest('.ui-mr'),f=wp.media({title:'Instagram post image',multiple:false,library:{type:'image'}});f.on('select',function(){var a=f.state().get('selection').first().toJSON();row.find('input[type=hidden]').val(a.id);row.find('img').attr('src',(a.sizes&&a.sizes.thumbnail?a.sizes.thumbnail.url:a.url));});f.open();});
		// Reel checkboxes: keep index aligned with rows
		$('form').on('submit',function(){box.children().each(function(i){$(this).find('input[type=checkbox]').attr('name','ig_m_reel['+i+']');$(this).find('input[type=hidden]').attr('name','ig_m_att['+i+']');$(this).find('input[type=url]').attr('name','ig_m_link['+i+']');$(this).find('input[type=text]').attr('name','ig_m_cap['+i+']');$(this).find('select[title="Show on"]').attr('name','ig_m_lang['+i+']');$(this).find('select[title="Row"]').attr('name','ig_m_row['+i+']');});});
	})(jQuery);
	</script>
	<?php
}
