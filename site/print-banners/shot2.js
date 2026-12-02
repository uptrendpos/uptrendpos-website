const {chromium}=require('playwright');(async()=>{const [,,file,out,sc]=process.argv;const b=await chromium.launch();const p=await b.newPage({viewport:{width:1131,height:1600},deviceScaleFactor:+sc||1});
await p.goto('file:///home/claude/banner/'+file);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(500);
const r=await p.evaluate(()=>{const o=[];const box=s=>[...document.querySelectorAll(s)];
box('.card,.inc,.cta,.tc,.kb,.chip,.fy,.fee,.sup,.pill,.promise,.strip').forEach(c=>{const cr=c.getBoundingClientRect();c.querySelectorAll('*').forEach(e=>{const r=e.getBoundingClientRect();if(r.width&&(r.right>cr.right+1||r.bottom>cr.bottom+1||r.left<cr.left-1||r.top<cr.top-1))o.push(c.className.slice(0,14)+' > '+e.tagName+'.'+String(e.className).slice(0,10)+' '+e.textContent.slice(0,22)+' '+Math.round(r.right-cr.right)+'/'+Math.round(r.bottom-cr.bottom))})});
const cols=document.querySelector('.cols'),nt=document.querySelector('.note'),cta=document.querySelector('.cta'),inc=document.querySelector('.inc'),st=document.querySelector('.strip');
const g=e=>e&&e.getBoundingClientRect();
return {issues:[...new Set(o)].slice(0,12),colsBottom:cols&&Math.round(g(cols).bottom),noteTop:Math.round(g(nt).top),noteBottom:Math.round(g(nt).bottom),ctaTop:Math.round(g(cta).top),
 c2Bottom:document.querySelector('.c2')&&Math.round(g(document.querySelector('.c2')).bottom),incTop:inc&&Math.round(g(inc).top),incBottom:inc&&Math.round(g(inc).bottom),stripB:st&&Math.round(g(st).bottom)}});
console.log(JSON.stringify(r));await p.screenshot({path:out});await b.close()})();
