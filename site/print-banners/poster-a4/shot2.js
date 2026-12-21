const {chromium}=require('playwright');(async()=>{const [,,file,out,W,H,S]=process.argv;const b=await chromium.launch();const p=await b.newPage({viewport:{width:+W,height:+H},deviceScaleFactor:+S});
await p.goto('file://'+__dirname+'/'+file);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(500);
const m=await p.evaluate(()=>{const R=e=>e.getBoundingClientRect();const out=[];
document.querySelectorAll('.part').forEach(pt=>{const pr=R(pt);pt.querySelectorAll('.in *').forEach(e=>{const r=R(e);if(r.width&&(r.bottom>pr.bottom+1||r.top<pr.top-1||r.right>pr.right+1||r.left<pr.left-1))out.push('OUT '+e.className+' '+(e.innerText||'').slice(0,30))})});
document.querySelectorAll('.tn,.ft,.t1,.su,.pill,.sub,h1 span,.mh,.num').forEach(e=>{if(e.scrollWidth>e.clientWidth+1||e.scrollHeight>e.clientHeight+2)out.push('CLIP '+e.className+' '+e.innerText.slice(0,30))});
const sec=s=>{const e=document.querySelector(s);return e?Math.round(R(e).top)+'-'+Math.round(R(e).bottom):null};
return {issues:out.slice(0,12),feats:sec('.feats'),sub:sec('.sub'),h1:sec('h1'),grid:sec('.grid'),fr:sec('.fr'),fb:sec('.fb')}});
console.log(JSON.stringify(m));await p.screenshot({path:out,type:out.endsWith('.jpg')?'jpeg':'png',quality:out.endsWith('.jpg')?88:undefined});await b.close()})();
