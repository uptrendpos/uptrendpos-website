const fs=require('fs'),{execSync}=require('child_process'),{chromium}=require('playwright');
const A='/home/claude/uptrendpos-site-assets',NEW='/home/claude/uptrendpos-website/kit/uptrendpos-site-kit/',OLD='/home/claude/mtest/h/old/kit/uptrendpos-site-kit/';
(async()=>{const b=await chromium.launch();
for(const [v,K] of [['new',NEW]]) for(const ur of [0,1]){
 let h=execSync(`KIT=${K} php /home/claude/mtest/h/hdr.php ${ur?'ur':'en'}`).toString().replace('is-solid is-static','is-dark').replace(/ is-light/,' is-dark');
 const faces=[400,500,600,700,800].map(w=>`@font-face{font-family:'Poppins';font-weight:${w};src:url(file://${K}assets/fonts/poppins-latin-${w}-normal.woff2)}`).join('')+`@font-face{font-family:'Jameel Noori Nastaleeq';unicode-range:U+0600-06FF,U+0750-077F,U+200C-200F,U+2066-2069,U+FB50-FDFF,U+FE70-FEFF;src:url(file://${A}/fonts/jameel-noori-nastaleeq-ur.woff2)}@font-face{font-family:'UTP Urdu Label';src:local('x'),url(file://${A}/fonts/jameel-noori-nastaleeq-ur.woff2)}`;
 const pg=fs.readFileSync(A+'/pages/'+(ur?'ur.html':'home.html'),'utf8');
 fs.writeFileSync('p.html',`<!doctype html><html ${ur?'lang="ur-PK" dir="rtl"':'lang="en"'}><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><style>${faces}body{margin:0}</style><link rel="stylesheet" href="file://${K}assets/css/utp.css"><script>window.UTPK={live:[],links:{},stage:{}};</script></head><body class="utp-site utp-has-nav utp-has-hero ${ur?'utp-ur-mode':''}">${h}${pg}<script src="file://${K}assets/js/utp.js"></script></body></html>`);
 for(const [w,hh] of [[1536,704],[1280,640],[1920,900]]){
  const c=await b.newContext({viewport:{width:w,height:hh}});const p=await c.newPage();const er=[];p.on('pageerror',e=>er.push(e.message));
  await p.goto('file:///home/claude/mtest/h/p.html');await p.waitForTimeout(500);await p.hover('.utn-mbtn');await p.waitForTimeout(500);
  await p.screenshot({path:`${v}-${ur?'ur':'en'}-${w}.png`});
  console.log(v,ur?'ur':'en',w,JSON.stringify(await p.evaluate(()=>{const m=document.querySelector('.utn-mega'),r=m.getBoundingClientRect(),l=[...document.querySelectorAll('.utn-logo img')].find(i=>i.offsetWidth).getBoundingClientRect();
   const cut=[...m.querySelectorAll('.utn-nm,small,strong,p,.utn-mbar li,a>span')].filter(e=>e.scrollWidth>e.clientWidth+1&&getComputedStyle(e).display!=='inline').map(e=>e.textContent.slice(0,40));
   const main=m.querySelector('.utn-mega-main').getBoundingClientRect(),side=m.querySelector('.utn-mega-side').getBoundingClientRect();
   const last=Math.max(...[...m.querySelectorAll('.utn-mega-main a')].map(a=>a.getBoundingClientRect().bottom));
   return {menu:[Math.round(r.width),Math.round(r.height)],logo:Math.round(l.width)+'x'+Math.round(l.height),emptyBelow:Math.round(main.bottom-last),main:Math.round(main.height),side:Math.round(side.height),out:m.scrollWidth>m.clientWidth,cut}})),er.length);
  await c.close();}}
await b.close()})()
