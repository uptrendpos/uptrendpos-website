const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();
for(const f of process.argv.slice(2)){const p=await b.newPage({viewport:{width:1131,height:1600},deviceScaleFactor:3});
await p.goto('file:///home/claude/banner/'+f+'.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(600);
const r=await p.evaluate(()=>{const g=s=>document.querySelector(s).getBoundingClientRect();const main=g('.main'),cta=g('.cta');
const o=[];document.querySelectorAll('.step,.ec,.bonus,.perk,.rule,.sp,.cta,.top').forEach(c=>{const cr=c.getBoundingClientRect();c.querySelectorAll('*').forEach(e=>{const r=e.getBoundingClientRect();if(r.width&&(r.right>cr.right+1||r.left<cr.left-1||r.bottom>cr.bottom+1))o.push(c.className+'>'+e.tagName+' '+e.textContent.slice(0,20))})});
const SAFE=108,H=1600,bad=[];document.querySelectorAll('.logo,.kick,h1,.sub,.h2,.step,.ec,.bonus,.perk,.rule,.sp,.cta').forEach(e=>{const r=e.getBoundingClientRect();if(r.top<SAFE||r.bottom>H-SAFE)bad.push(e.className||e.tagName)});
const kids=[...document.querySelector('.main').children];const contentBottom=Math.round(Math.max(...kids.map(k=>k.getBoundingClientRect().bottom)));
const mm=document.querySelector('.main');const over=mm.scrollHeight-mm.clientHeight;
return {over,safe:bad.length?'FAIL '+[...new Set(bad)].join(','):'ok',contentBottom,slack:Math.round(cta.top-contentBottom),mainBottom:Math.round(main.bottom),ctaTop:Math.round(cta.top),ctaBottom:Math.round(cta.bottom),gap:Math.round(cta.top-main.bottom),issues:[...new Set(o)].slice(0,8)}});
console.log(f,JSON.stringify(r));await p.screenshot({path:'/home/claude/banner/'+f+'.png'});}
await b.close();})();
