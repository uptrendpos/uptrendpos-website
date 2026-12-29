<?php
error_reporting(E_ALL & ~E_DEPRECATED & ~E_WARNING);
$UR = ($argv[1] ?? '') === 'ur'; $PG = $argv[2] ?? 'home';
define('ABSPATH','/'); $K = getenv('KIT') ?: '/home/claude/uptrendpos-website/kit/uptrendpos-site-kit/'; if (substr($K,-1)!=='/') $K.='/';
define('UTPK_DIR',$K); define('UTPK_URL','file://'.$K); define('UTPK_VERSION','x'); define('HOUR_IN_SECONDS',3600); define('DAY_IN_SECONDS',86400); define('MINUTE_IN_SECONDS',60);
class WP_Error{} class WP_Post{public $ID=1;public $post_status="publish";public $post_type="page";public $post_parent=0;public $post_content="";public $post_title="";public $post_name='home';}
function esc_html($s){return htmlspecialchars((string)$s,ENT_QUOTES,'UTF-8',false);} function esc_attr($s){return esc_html($s);} function esc_url($s){return str_replace('&','&#038;',(string)$s);} 
function home_url($p=''){return 'https://uptrendpos.com'.$p;} function add_action(){} function add_filter(){} function add_shortcode(){} function register_activation_hook(){}
function get_transient($k){ global $LIVE; return $k==='utpk_live'?$LIVE:false;} function set_transient(){} function delete_transient(){} function get_option($k,$d=false){ return $k==='page_on_front'?18:$d; }
function is_singular(){return true;} function get_queried_object_id(){ global $UR; return $UR?3204:18;} function get_post_field(){ global $PG; return $PG;} function get_post_status(){return 'publish';}
function get_posts($a=array()){ return array(3204);} function get_page_by_path(){ $p=new WP_Post; $p->ID=3204; return $p;} function get_post($id=0){$p=new WP_Post;$p->ID=$id;return $p;} function get_post_meta(){return '';} function get_permalink(){return 'https://uptrendpos.com/ur/';}
function wp_parse_args($a,$b){return array_merge($b,(array)$a);} function apply_filters($t,$v){return $v;} function is_front_page(){return true;} function is_admin(){return false;} function trailingslashit($s){return rtrim($s,'/').'/';} function sanitize_title($s){return $s;} function wp_json_encode($x,$o=0){return json_encode($x,$o);} function is_page(){return true;} function is_home(){return false;} function is_404(){return false;} function get_the_ID(){return 18;} function number_format_i18n($n){return number_format($n);} function update_option(){} function wp_cache_get(){return false;} function wp_cache_set(){} function absint($n){return (int)$n;} function wp_strip_all_tags($s){return strip_tags($s);} function is_wp_error(){return false;} function register_rest_route(){} function wp_upload_dir(){return array('basedir'=>'/tmp','baseurl'=>'x');}
function utpk_find_page(){return 18;} function wp_get_post_parent_id(){return 0;} function is_user_logged_in(){return false;}
$d=json_decode(file_get_contents($K.'data/industries.json'),true); $LIVE=array('industries','pos-software-features','fbr-pos-integration','pos-software-pricing','download-pos-software','about-uptrendpos','contact-us');
foreach($d['types'] as $t){$LIVE[]=$t['slug'];}
foreach(array('config','front','urdu','catalog') as $f){ require_once $K.'inc/'.$f.'.php'; }
if($UR){ $h=utpk_header_html(); if(strpos($h,'صنعت')===false && !preg_match('/[\x{0600}-\x{06FF}]{3}/u',strip_tags($h))) fwrite(STDERR,"NOT URDU\n"); echo $h; } else { echo utpk_header_html(); }
echo utpk_sprite();
