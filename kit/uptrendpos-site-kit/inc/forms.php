<?php
/**
 * 1.9.13 Demo request forms (Fluent Forms on /contact-us/ and /ur/contact-us/).
 *
 * The forms promise a WhatsApp reply, so they ask for a WhatsApp number (field name "phone").
 * Free Fluent Forms has no phone field type, so the number is a text field of type "tel" and
 * is checked here: a Pakistani mobile number (03xx xxxxxxx, +92 3xx xxxxxxx or 92 3xx...).
 */

if ( ! defined( 'ABSPATH' ) ) {
	exit;
}

/** Digits of a Pakistani mobile number in the form 03xxxxxxxxx, or '' when it is not one. */
function utpk_pk_mobile( $raw ) {
	$d = preg_replace( '/\D+/', '', (string) $raw );
	if ( preg_match( '/^(?:0092|92)(3\d{9})$/', $d, $m ) ) {
		return '0' . $m[1];
	}
	if ( preg_match( '/^0?(3\d{9})$/', $d, $m ) ) {
		return '0' . $m[1];
	}
	return '';
}

add_filter( 'fluentform/validate_input_item_input_text', function ( $error, $field, $form_data, $fields = array(), $form = null ) {
	if ( $error || 'phone' !== ( $field['name'] ?? '' ) ) {
		return $error;
	}
	$val = isset( $form_data['phone'] ) ? (string) $form_data['phone'] : '';
	if ( '' === trim( $val ) ) {
		return $error; // the required rule gives its own message
	}
	if ( '' !== utpk_pk_mobile( $val ) ) {
		return $error;
	}
	$ur = $form && isset( $form->title ) && false !== stripos( (string) $form->title, 'urdu' );
	return $ur ? 'درست موبائل نمبر لکھیں، جیسے 03001234567' : 'Please enter a valid mobile number, e.g. 0300 1234567';
}, 20, 5 );

/* Save the number in one clean format (03xxxxxxxxx) so the sales team can tap it in WhatsApp. */
add_filter( 'fluentform/insert_response_data', function ( $data ) {
	if ( isset( $data['phone'] ) ) {
		$n = utpk_pk_mobile( $data['phone'] );
		if ( '' !== $n ) {
			$data['phone'] = $n;
		}
	}
	return $data;
}, 20, 1 );
