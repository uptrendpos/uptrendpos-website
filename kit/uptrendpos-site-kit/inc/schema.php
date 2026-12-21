<?php
/**
 * Schema. Merged into Rank Math's own graph (same @ids, nothing duplicated):
 * - Organization (brand facts, address, contact points with support hours, map, knowsAbout)
 * - SoftwareApplication #software (features, platforms, 3 plan offers, download links)
 * - WebPage: about #software, publisher, reviewedBy (EEAT), lastReviewed, page image, audience for business-type pages
 * - FAQPage built from the FAQ list on the page (only the questions shown)
 * - Industries hub: CollectionPage + ItemList of LIVE business-type pages (grows on its own)
 * - BreadcrumbList for every page when Rank Math does not print one
 * - Generic "Article" node removed on pages
 * If Rank Math is switched off, the same graph is printed by this plugin.
 */

if ( ! defined( 'ABSPATH' ) ) {
	exit;
}

function utpk_home() {
	return trailingslashit( home_url( '/' ) );
}

function utpk_schema_org() {
	$b = utpk_brand();
	return array(
		'@type'         => 'Organization',
		'@id'           => utpk_home() . '#organization',
		'name'          => $b['name'],
		'alternateName' => $b['alt_name'],
		'url'           => utpk_home(),
		'logo'          => array(
			'@type'  => 'ImageObject',
			'@id'    => utpk_home() . '#logo',
			'url'    => home_url( '/wp-content/uploads/uptrend-POS-Logo.png' ),
			'width'  => 512,
			'height' => 512,
		),
		'image'         => array( '@id' => utpk_home() . '#logo' ),
		'description'   => 'UpTrendPos makes POS and accounting software for Pakistani shops: offline billing, stock, udhaar khata, purchases, accounts and FBR invoices on Windows, Android and the web.',
		'slogan'        => 'Simple POS software for every Pakistani shop',
		'email'         => $b['email'],
		'telephone'     => $b['phone'],
		'address'       => array(
			'@type'           => 'PostalAddress',
			'streetAddress'   => $b['street'],
			'addressLocality' => $b['city'],
			'addressRegion'   => $b['region'],
			'postalCode'      => $b['postcode'],
			'addressCountry'  => $b['country'],
		),
		// 1.9.15: the Sahiwal office is a LocalBusiness (address, phones, hours = Google Business Profile)
		'location'      => array(
			'@type'     => 'LocalBusiness',
			'@id'       => utpk_home() . '#office',
			'name'      => 'UpTrendPos office, Sahiwal',
			'url'       => utpk_home(),
			'image'     => home_url( '/wp-content/uploads/uptrend-POS-Logo.png' ),
			'telephone' => $b['phone'],
			'email'     => $b['email'],
			'address'   => array(
				'@type'           => 'PostalAddress',
				'streetAddress'   => $b['street'],
				'addressLocality' => $b['city'],
				'addressRegion'   => $b['region'],
				'postalCode'      => $b['postcode'],
				'addressCountry'  => $b['country'],
			),
			'hasMap'    => $b['map'],
			'geo'       => array( '@type' => 'GeoCoordinates', 'latitude' => $b['lat'], 'longitude' => $b['lng'] ),
			'openingHoursSpecification' => array(
				'@type'     => 'OpeningHoursSpecification',
				'dayOfWeek' => $b['support_days'],
				'opens'     => $b['support_open'],
				'closes'    => $b['support_close'],
			),
			'parentOrganization' => array( '@id' => utpk_home() . '#organization' ),
		),
		'areaServed'    => array( '@type' => 'Country', 'name' => 'Pakistan' ),
		'knowsAbout'    => array( 'POS software', 'Point of sale', 'Inventory management', 'Udhaar khata (customer credit ledger)', 'Installment sales', 'Double-entry accounting', 'FBR POS integration', 'Offline-first billing', 'Thermal receipt printing' ),
		'contactPoint'  => array(
			array(
				'@type'             => 'ContactPoint',
				'telephone'         => $b['phone'],
				'contactType'       => 'sales',
				'email'             => $b['email'],
				'availableLanguage' => array( 'en', 'ur' ),
				'areaServed'        => $b['country'],
			),
			array(
				'@type'             => 'ContactPoint',
				'telephone'         => $b['phone2'],
				'contactType'       => 'sales',
				'email'             => $b['email'],
				'availableLanguage' => array( 'en', 'ur' ),
				'areaServed'        => $b['country'],
			),
			array(
				'@type'             => 'ContactPoint',
				'telephone'         => $b['phone'],
				'contactType'       => 'customer support',
				'email'             => $b['email'],
				'url'               => home_url( '/support/' ),
				'availableLanguage' => array( 'en', 'ur' ),
				'areaServed'        => $b['country'],
				'hoursAvailable'    => array(
					'@type'     => 'OpeningHoursSpecification',
					'dayOfWeek' => $b['support_days'],
					'opens'     => $b['support_open'],
					'closes'    => $b['support_close'],
				),
			),
		),
		'sameAs'        => $b['same_as'],
	);
}

function utpk_schema_software() {
	$b      = utpk_brand();
	$offers = array();
	foreach ( $b['plans'] as $name => $price ) {
		$offers[] = array(
			'@type'              => 'Offer',
			'name'               => $name . ' plan',
			'price'              => (string) $price,
			'priceCurrency'      => 'PKR',
			'url'                => home_url( '/pos-software-pricing/' ),
			'availability'       => 'https://schema.org/InStock',
			'priceSpecification' => array(
				'@type'            => 'UnitPriceSpecification',
				'price'            => (string) $price,
				'priceCurrency'    => 'PKR',
				'billingDuration'  => 'P1M',
				'unitText'         => 'month',
			),
		);
	}
	$node = array(
		'@type'                  => 'SoftwareApplication',
		'@id'                    => utpk_home() . '#software',
		'name'                   => $b['name'],
		'applicationCategory'    => 'BusinessApplication',
		'applicationSubCategory' => 'Point of Sale',
		'operatingSystem'        => 'Windows 10, Windows 11, Android, Web browser',
		'description'            => 'POS and accounting software for Pakistani businesses with offline billing, inventory, udhaar khata, installments, multi-branch control and FBR-ready invoices.',
		'image'                  => home_url( '/wp-content/uploads/uptrend-POS-Logo.png' ),
		'url'                    => utpk_home(),
		'installUrl'             => $b['app'],
		'inLanguage'             => 'en-PK',
		'publisher'              => array( '@id' => utpk_home() . '#organization' ),
		'featureList'            => array( 'Offline billing with auto sync', 'Barcode billing', 'Sell by carton, pack, piece or kg', 'Udhaar khata (customer ledger)', 'Stock, low stock and expiry alerts', 'Purchase orders, GRN and supplier ledger', 'Bills and reports on WhatsApp as picture or PDF', 'Thermal printing from an Android phone by USB Type-C', 'Quotations with convert to sale', 'Double-entry accounts and profit reports', 'Multi-branch stock and prices', 'FBR invoice number and QR code' ),
		'offers'                 => $offers,
	);
	$dl = array_values( array_filter( array( utpk_download( 'exe' )['url'], utpk_download( 'apk' )['url'] ) ) );
	if ( $dl ) {
		$node['downloadUrl'] = count( $dl ) > 1 ? $dl : $dl[0];
	}
	return $node;
}

function utpk_schema_faq_items( $post_id ) {
	$html = utpk_page_html( $post_id );
	if ( false === strpos( $html, 'utp-faq-list' ) ) {
		return array();
	}
	$html  = substr( $html, strpos( $html, 'utp-faq-list' ) );
	$items = array();
	if ( preg_match_all( '#<details[^>]*>\s*<summary[^>]*>(.*?)</summary>(.*?)</details>#is', $html, $m, PREG_SET_ORDER ) ) {
		foreach ( $m as $row ) {
			$q = trim( html_entity_decode( wp_strip_all_tags( $row[1] ), ENT_QUOTES, 'UTF-8' ) );
			$a = trim( preg_replace( '/\s+/', ' ', html_entity_decode( wp_strip_all_tags( $row[2] ), ENT_QUOTES, 'UTF-8' ) ) );
			if ( '' !== $q && '' !== $a ) {
				$items[] = array( '@type' => 'Question', 'name' => $q, 'acceptedAnswer' => array( '@type' => 'Answer', 'text' => $a ) );
			}
		}
	}
	return $items;
}

function utpk_is_hub( $post_id ) {
	return $post_id && 'page' === get_post_type( $post_id ) && utpk_brand()['hub_slug'] === get_post_field( 'post_name', $post_id ) && ( ! wp_get_post_parent_id( $post_id ) || utpk_ur_is_twin( $post_id ) );
}

function utpk_industry_slug_of( $post_id ) {
	$parent = (int) wp_get_post_parent_id( $post_id );
	if ( ! $parent || utpk_brand()['hub_slug'] !== get_post_field( 'post_name', $parent ) ) {
		return '';
	}
	return (string) get_post_field( 'post_name', $post_id );
}

function utpk_short_name( $post_id ) {
	if ( utpk_ur_is_twin( $post_id ) ) {
		return trim( wp_strip_all_tags( get_the_title( $post_id ) ) ); // 1.7.0: Urdu pages use their Urdu title
	}
	if ( utpk_ur_home_id() === (int) $post_id ) {
		return 'ہوم';
	}
	$slug = utpk_industry_slug_of( $post_id );
	if ( '' !== $slug ) {
		$t = utpk_industry( $slug );
		if ( $t ) {
			return $t['name'];
		}
	}
	$names = array(
		'industries'            => 'Industries',
		'privacy-policy'        => 'Privacy Policy',
		'terms-and-conditions'  => 'Terms and Conditions',
		'one-time-license-terms' => 'One-Time License Terms',
		'pos-software-features'  => 'Features',
		'delete-account'         => 'Delete Account',
		'pos-software-guide'     => 'Help Center',
		'field-marketing-jobs'   => 'Field Marketing Jobs',
		'offline-pos-software'          => 'Offline POS Software', // 1.9.15
		'udhaar-khata-app'              => 'Udhaar Khata App',
		'inventory-management-software' => 'Inventory Management Software',
		'installment-software'          => 'Installment Software',
		'barcode-billing-software'      => 'Barcode Billing Software',
		'android-pos-app'               => 'Android POS App',
		'multi-branch-pos-software'     => 'Multi-Branch POS Software',
		'pos-software-sahiwal'          => 'POS Software in Sahiwal',
		'support'               => 'Support',
		'fbr-pos-integration'   => 'FBR POS Integration',
		'pos-software-pricing'  => 'Pricing',
		'download-pos-software' => 'Download',
		'about-uptrendpos'      => 'About UpTrendPos',
		'contact-us'            => 'Contact Us',
		'ur'                    => 'اردو',
	);
	$name = (string) get_post_field( 'post_name', $post_id );
	return isset( $names[ $name ] ) ? $names[ $name ] : trim( wp_strip_all_tags( get_the_title( $post_id ) ) );
}

function utpk_schema_breadcrumb( $post_id ) {
	$url = get_permalink( $post_id );
	if ( ! $url || (int) get_option( 'page_on_front' ) === (int) $post_id ) {
		return array();
	}
	$trail = array( array( 'Home', utpk_home() ) );
	if ( utpk_ur_is_twin( $post_id ) ) {
		$trail = array(); // 1.7.0: Urdu trail starts at /ur/ (its first ancestor)
	}
	foreach ( array_reverse( get_post_ancestors( $post_id ) ) as $anc ) {
		$trail[] = array( utpk_short_name( $anc ), get_permalink( $anc ) );
	}
	$trail[] = array( utpk_short_name( $post_id ), $url );
	$items   = array();
	foreach ( $trail as $i => $t ) {
		$items[] = array( '@type' => 'ListItem', 'position' => $i + 1, 'name' => $t[0], 'item' => $t[1] );
	}
	return array( '@type' => 'BreadcrumbList', '@id' => $url . '#breadcrumb', 'itemListElement' => $items );
}

function utpk_schema_hub_list( $post_id ) {
	if ( ! utpk_is_hub( $post_id ) ) {
		return array();
	}
	$kids  = get_pages( array( 'parent' => $post_id, 'post_status' => 'publish', 'sort_column' => 'menu_order,post_title' ) );
	$items = array();
	foreach ( (array) $kids as $p ) {
		if ( ! utpk_is_live( $p->post_name ) ) {
			continue;
		}
		$t       = utpk_industry( $p->post_name );
		$items[] = array( '@type' => 'ListItem', 'position' => count( $items ) + 1, 'name' => ( $t && ! utpk_ur_is_twin( $p->ID ) ) ? $t['name'] : wp_strip_all_tags( get_the_title( $p->ID ) ), 'url' => get_permalink( $p->ID ) );
	}
	if ( ! $items ) {
		return array();
	}
	return array( '@type' => 'ItemList', '@id' => get_permalink( $post_id ) . '#business-types', 'name' => 'POS software by business type', 'numberOfItems' => count( $items ), 'itemListElement' => $items );
}

function utpk_schema_reviewer() {
	$name = trim( (string) utpk_opt( 'reviewer_name' ) );
	if ( '' === $name ) {
		return array( '@id' => utpk_home() . '#organization' );
	}
	$p = array( '@type' => 'Person', '@id' => utpk_home() . '#reviewer', 'name' => $name, 'worksFor' => array( '@id' => utpk_home() . '#organization' ) );
	if ( '' !== trim( (string) utpk_opt( 'reviewer_title' ) ) ) {
		$p['jobTitle'] = trim( (string) utpk_opt( 'reviewer_title' ) );
	}
	if ( '' !== trim( (string) utpk_opt( 'reviewer_url' ) ) ) {
		$p['sameAs'] = esc_url_raw( trim( (string) utpk_opt( 'reviewer_url' ) ) );
	}
	return $p;
}

function utpk_has_type( $node, $type ) {
	if ( ! is_array( $node ) || ! isset( $node['@type'] ) ) {
		return false;
	}
	$t = $node['@type'];
	return is_array( $t ) ? in_array( $type, $t, true ) : ( $type === $t );
}

/* Extra nodes + WebPage enrichment for the current page, applied to a graph array */
function utpk_schema_apply( $data ) {
	$webpage_key = null;
	$has_crumb   = false;
	$has_org     = false; // 1.9.3
	$has_site    = false;
	foreach ( $data as $key => $node ) {
		if ( utpk_has_type( $node, 'Organization' ) || ( is_array( $node ) && isset( $node['@id'] ) && utpk_home() . '#organization' === $node['@id'] ) ) {
			$data[ $key ] = array_merge( $node, utpk_schema_org() );
			$has_org      = true;
		}
		if ( utpk_has_type( $node, 'WebSite' ) ) {
			$has_site = true;
		}
		if ( is_array( $node ) && isset( $node['@id'] ) && is_string( $node['@id'] ) && '#webpage' === substr( $node['@id'], -8 ) ) {
			$webpage_key = $key;
		}
		if ( utpk_has_type( $node, 'BreadcrumbList' ) ) {
			$has_crumb = true;
		}
		if ( is_page() && ( utpk_has_type( $node, 'Article' ) || utpk_has_type( $node, 'BlogPosting' ) ) ) {
			unset( $data[ $key ] );
		}
		if ( is_page() && utpk_has_type( $node, 'Person' ) && isset( $node['@id'] ) && false !== strpos( (string) $node['@id'], '/author/' ) ) {
			unset( $data[ $key ] );
		}
	}
	$data['UtpSoftware'] = utpk_schema_software();
	// 1.9.3: Rank Math sends no Organization / WebSite / WebPage nodes on this site, so the references
	// (#organization, #website, #webpage) pointed at nothing. Add them when missing; JSON-LD only, nothing visible changes.
	if ( ! $has_org ) {
		$data['UtpOrg'] = utpk_schema_org();
	}
	if ( ! $has_site ) {
		$data['UtpWebSite'] = array( '@type' => 'WebSite', '@id' => utpk_home() . '#website', 'url' => utpk_home(), 'name' => 'UpTrendPos', 'inLanguage' => array( 'en-PK', 'ur-PK' ), 'publisher' => array( '@id' => utpk_home() . '#organization' ) );
	}

	if ( is_singular() ) {
		$pid = get_queried_object_id();
		$url = get_permalink( $pid );
		if ( null === $webpage_key && $url ) { // 1.9.3
			$desc = trim( (string) get_post_meta( $pid, 'rank_math_description', true ) );
			$node = array( '@type' => 'WebPage', '@id' => $url . '#webpage', 'url' => $url, 'name' => wp_strip_all_tags( wp_get_document_title() ), 'isPartOf' => array( '@id' => utpk_home() . '#website' ), 'datePublished' => get_the_date( 'c', $pid ), 'dateModified' => get_the_modified_date( 'c', $pid ) );
			if ( '' !== $desc ) {
				$node['description'] = $desc;
			}
			$data['UtpWebPage'] = $node;
			$webpage_key        = 'UtpWebPage';
		}

		if ( null !== $webpage_key ) {
			$wp                = $data[ $webpage_key ];
			$wp['about']       = array( '@id' => utpk_home() . '#software' );
			$wp['publisher']   = array( '@id' => utpk_home() . '#organization' );
			$wp['inLanguage']  = utpk_is_ur() ? 'ur-PK' : 'en-PK';
			$reviewer          = utpk_schema_reviewer();
			if ( isset( $reviewer['@type'] ) ) {
				$data['UtpReviewer'] = $reviewer;
				$wp['reviewedBy']    = array( '@id' => $reviewer['@id'] );
			} else {
				$wp['reviewedBy'] = $reviewer;
			}
			$wp['lastReviewed'] = get_the_modified_date( 'Y-m-d', $pid );
			$slug               = utpk_industry_slug_of( $pid );
			if ( '' !== $slug ) {
				$t                = utpk_industry( $slug );
				$wp['audience']   = array( '@type' => 'BusinessAudience', 'audienceType' => $t ? $t['audience'] : utpk_short_name( $pid ) );
			}
			if ( utpk_is_hub( $pid ) ) {
				$wp['@type'] = 'CollectionPage';
				$list        = utpk_schema_hub_list( $pid );
				if ( $list ) {
					$data['UtpBusinessTypes'] = $list;
					$wp['mainEntity']         = array( '@id' => $list['@id'] );
				}
			}
			$img = utpk_page_image( $pid );
			if ( '' !== $img && empty( $wp['primaryImageOfPage'] ) ) {
				$data['UtpPageImage']     = array( '@type' => 'ImageObject', '@id' => $url . '#pageimage', 'url' => $img, 'contentUrl' => $img, 'width' => 1200, 'height' => 900 );
				$wp['primaryImageOfPage'] = array( '@id' => $url . '#pageimage' );
			}
			if ( ! $has_crumb ) {
				$crumb = utpk_schema_breadcrumb( $pid );
				if ( $crumb ) {
					$data['UtpBreadcrumb'] = $crumb;
					$wp['breadcrumb']      = array( '@id' => $crumb['@id'] );
				}
			}
			$data[ $webpage_key ] = $wp;
		}

		$data = utpk_schema_guide( $data, $pid, $url, $webpage_key ); // 1.9.1
		$data = utpk_schema_job( $data, $pid, $url ); // 1.9.7

		$faq = utpk_schema_faq_items( $pid );
		if ( $url && $faq ) {
			$data['UtpFAQ'] = array( '@type' => 'FAQPage', '@id' => $url . '#faq', 'isPartOf' => array( '@id' => $url . '#webpage' ), 'mainEntity' => $faq );
		}
	}
	return $data;
}

/* 1.9.1 Help Center schema. Hub (/pos-software-guide/ and its Urdu twin): ItemList of topics (+ CollectionPage when a
   WebPage node exists). Topic page: TechArticle + BreadcrumbList. Works with or without Rank Math's WebPage node. */
function utpk_schema_guide( $data, $pid, $url, $webpage_key ) {
	if ( ! $pid || ! $url ) {
		return $data;
	}
	$pname  = (string) get_post_field( 'post_name', $pid );
	$parent = (int) wp_get_post_parent_id( $pid );
	$ur     = utpk_is_ur();
	if ( 'pos-software-guide' === $pname && ( ! $parent || utpk_ur_is_twin( $pid ) ) ) {
		$items = array();
		foreach ( (array) get_pages( array( 'parent' => $pid, 'post_status' => 'publish', 'sort_column' => 'menu_order,post_title' ) ) as $p ) {
			$items[] = array( '@type' => 'ListItem', 'position' => count( $items ) + 1, 'name' => wp_strip_all_tags( get_the_title( $p->ID ) ), 'url' => get_permalink( $p->ID ) );
		}
		if ( $items ) {
			$data['UtpGuideTopics'] = array( '@type' => 'ItemList', '@id' => $url . '#topics', 'name' => $ur ? 'UpTrendPos مدد کا مرکز' : 'UpTrendPos Help Center', 'numberOfItems' => count( $items ), 'itemListElement' => $items );
			if ( null !== $webpage_key && isset( $data[ $webpage_key ] ) ) {
				$data[ $webpage_key ]['@type']      = 'CollectionPage';
				$data[ $webpage_key ]['mainEntity'] = array( '@id' => $url . '#topics' );
			}
		}
		return $data;
	}
	if ( ! $parent || 'pos-software-guide' !== get_post_field( 'post_name', $parent ) ) {
		return $data;
	}
	$head = trim( preg_replace( '/\s*\|\s*UpTrendPos\s*$/u', '', (string) get_post_meta( $pid, 'rank_math_title', true ) ) );
	$art  = array(
		'@type'            => 'TechArticle',
		'@id'              => $url . '#article',
		'headline'         => mb_substr( '' !== $head ? $head : wp_strip_all_tags( get_the_title( $pid ) ), 0, 110 ),
		'description'      => (string) get_post_meta( $pid, 'rank_math_description', true ),
		'inLanguage'       => $ur ? 'ur-PK' : 'en-PK',
		'datePublished'    => get_the_date( 'c', $pid ),
		'dateModified'     => get_the_modified_date( 'c', $pid ),
		'author'           => array( '@type' => 'Organization', 'name' => 'UpTrendPos', 'url' => utpk_home() ),
		'publisher'        => array( '@id' => utpk_home() . '#organization' ),
		'about'            => array( '@id' => utpk_home() . '#software' ),
		'mainEntityOfPage' => $url,
		'proficiencyLevel' => 'Beginner',
	);
	$img = utpk_page_image( $pid );
	if ( '' !== $img ) {
		$art['image'] = $img;
	}
	$data['UtpArticle'] = $art;
	$has_crumb = false;
	foreach ( $data as $node ) {
		$has_crumb = $has_crumb || utpk_has_type( $node, 'BreadcrumbList' );
	}
	if ( ! $has_crumb ) {
		$crumb = utpk_schema_breadcrumb( $pid );
		if ( $crumb ) {
			$data['UtpBreadcrumb'] = $crumb;
		}
	}
	return $data;
}

/* Rank Math active: merge into its graph */
add_filter( 'rank_math/json_ld', function ( $data, $jsonld ) {
	if ( ! utpk_opt( 'schema' ) || ! is_array( $data ) || function_exists( 'utp_schema_config' ) ) {
		return $data; // old WPCode snippet still active: let it run alone until it is switched off
	}
	return utpk_schema_apply( $data );
}, 99, 2 );

/* Rank Math not active: print the same graph */
add_action( 'wp_head', function () {
	if ( defined( 'RANK_MATH_VERSION' ) || ! utpk_opt( 'schema' ) || function_exists( 'utp_schema_config' ) || ! utpk_front_ok() ) {
		return;
	}
	$graph = array(
		'org'     => utpk_schema_org(),
		'website' => array( '@type' => 'WebSite', '@id' => utpk_home() . '#website', 'url' => utpk_home(), 'name' => 'UpTrendPos', 'inLanguage' => 'en-PK', 'publisher' => array( '@id' => utpk_home() . '#organization' ) ),
	);
	if ( is_singular() ) {
		$pid              = get_queried_object_id();
		$graph['webpage'] = array( '@type' => 'WebPage', '@id' => get_permalink( $pid ) . '#webpage', 'url' => get_permalink( $pid ), 'name' => wp_get_document_title(), 'isPartOf' => array( '@id' => utpk_home() . '#website' ) );
	}
	$graph = utpk_schema_apply( $graph );
	echo '<script type="application/ld+json">' . wp_json_encode( array( '@context' => 'https://schema.org', '@graph' => array_values( $graph ) ), JSON_UNESCAPED_SLASHES | JSON_UNESCAPED_UNICODE ) . '</script>' . "\n"; // phpcs:ignore WordPress.Security.EscapeOutput
}, 20 );

/* 1.9.7 JobPosting on /field-marketing-jobs/ (English page only; the Urdu twin is the same job). Commission job, no salary. */
function utpk_schema_job( $data, $pid, $url ) {
	if ( 'field-marketing-jobs' !== (string) get_post_field( 'post_name', $pid ) || ( function_exists( 'utpk_is_ur' ) && utpk_is_ur() ) || ! $url ) {
		return $data;
	}
	$b     = utpk_brand();
	$start = get_post_time( 'Y-m-d', true, $pid );
	$data['UtpJob'] = array(
		'@type'              => 'JobPosting',
		'@id'                => $url . '#job',
		'title'              => 'Field Marketing Partner',
		'description'        => '<p>Visit shops in your city, show them UpTrendPos POS software and send interested shop owners to our team. Free 2-day training at our office in Sahiwal. Commission once for every new customer, a monthly bonus at 5 and 10 sales, paid every Saturday. No salary and no target.</p>',
		'datePosted'         => $start,
		'validThrough'       => gmdate( 'Y-m-d', strtotime( '+90 days' ) ),
		'employmentType'     => array( 'PART_TIME', 'FULL_TIME', 'CONTRACTOR' ),
		'hiringOrganization' => array( '@type' => 'Organization', 'name' => 'UpTrendPos', 'sameAs' => home_url( '/' ), 'logo' => get_site_icon_url( 512 ) ),
		'jobLocation'        => array( '@type' => 'Place', 'address' => array( '@type' => 'PostalAddress', 'streetAddress' => $b['street'] ?? '', 'addressLocality' => $b['city'] ?? 'Sahiwal', 'postalCode' => $b['postcode'] ?? '', 'addressRegion' => 'Punjab', 'addressCountry' => 'PK' ) ),
		'directApply'        => false,
		'industry'           => 'Software',
		'occupationalCategory' => 'Field sales and marketing',
	);
	return $data;
}
