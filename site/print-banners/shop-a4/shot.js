const {chromium}=require('playwright');(async()=>{const [,,file,out,W,H,S]=process.argv;const b=await chromium.launch();const p=await b.newPage({viewport:{width:+W,height:+H},deviceScaleFactor:+S});
await p.goto('file://'+__dirname+'/'+file);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
const m=await p.evaluate(()=>{const r=s=>document.querySelector(s).getBoundingClientRect();const cols=[...document.querySelectorAll('.col')].map(c=>Math.round(c.getBoundingClientRect().bottom));
const over=[...document.querySelectorAll('li span:last-child,.ct span,.cta *')].filter(e=>e.scrollWidth>e.clientWidth+1).length;
return {h1w:Math.round(r('h1').width),topH:Math.round(r('.top').height),cols,why:Math.round(r('.why').bottom),cta:Math.round(r('.cta').top),ctaB:Math.round(r('.cta').bottom),over,lines:[...document.querySelectorAll('li')].filter(l=>l.getBoundingClientRect().height>40).map(l=>l.innerText)}});
console.log(JSON.stringify(m));
await p.screenshot({path:out,type:out.endsWith('.jpg')?'jpeg':'png',quality:out.endsWith('.jpg')?90:undefined});await b.close()})();
