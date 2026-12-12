const {chromium}=require('playwright');(async()=>{const [,,file,out,sc]=process.argv;const b=await chromium.launch();const p=await b.newPage({viewport:{width:1131,height:1600},deviceScaleFactor:+sc||1});
await p.goto('file:///home/claude/banner/'+file);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(400);
const r=await p.evaluate(()=>{const o=[];const g=e=>e.getBoundingClientRect();
document.querySelectorAll('.card,.inc,.cta,.tc,.kb,.chip,.fy,.fee,.sup,.pill,.promise,.strip,.qrow,.qthen,.qbi').forEach(c=>{const cr=g(c);c.querySelectorAll('*').forEach(e=>{const r=g(e);if(r.width&&(r.right>cr.right+1||r.bottom>cr.bottom+1||r.left<cr.left-1||r.top<cr.top-1))o.push(c.className.slice(0,10)+'>'+e.tagName+'.'+String(e.className).slice(0,8)+' '+e.textContent.slice(0,18)+' '+Math.round(r.right-cr.right)+'/'+Math.round(r.bottom-cr.bottom))})});
const cards=[...document.querySelectorAll('.card')].map(c=>Math.round(g(c).bottom));const q=s=>{const e=document.querySelector(s);return e?[Math.round(g(e).top),Math.round(g(e).bottom)]:null};
return {issues:[...new Set(o)].slice(0,14),cards,inc:q('.inc'),strip:q('.strip'),note:q('.note'),cta:q('.cta'),cols:q('.cols')}});
console.log(JSON.stringify(r));if(out)await p.screenshot({path:out});await b.close()})();
