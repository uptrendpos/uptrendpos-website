// Urdu page overlap check (14 Dec 2026, Abdul: no broken / overlapping content on Urdu pages).
// Fails when a number badge or icon (pseudo-element or absolute child) sits on text, when two texts overlap,
// or when the page scrolls sideways. Renders each page with the live plugin CSS at 1440 and 390.
// node overlap_check.js <page.html> [...]   -> prints each problem and "issues: N" (exit 1 when N > 0)
const fs=require('fs'),path=require('path'),{chromium}=require('playwright');
const KIT=process.env.KIT||'/home/claude/uptrendpos-website/kit/uptrendpos-site-kit',A=process.env.ASSETS||'/home/claude/uptrendpos-site-assets',f=p=>'file://'+p;
const jnn=fs.existsSync('/home/claude/banner/jnn.woff2')?'/home/claude/banner/jnn.woff2':A+'/fonts/jameel-noori-nastaleeq-ur.woff2';
const faces=[400,500,600,700,800].map(w=>`@font-face{font-family:'Poppins';font-weight:${w};src:url(${f(KIT+'/assets/fonts/poppins-latin-'+w+'-normal.woff2')})}`).join('')+`@font-face{font-family:'Jameel Noori Nastaleeq';src:url(${f(jnn)})}`;
(async()=>{const b=await chromium.launch();let total=0;
for(const pg of process.argv.slice(2)){
 const doc=`<!doctype html><html lang="ur-PK" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><style>${faces} body{margin:0;background:#fff}</style><link rel="stylesheet" href="${f(KIT+'/assets/css/utp.css')}"><script>window.UTPK={live:[],links:{},stage:{}};</script></head><body class="utp-site utp-ur-mode">${fs.readFileSync(pg,'utf8')}<script src="${f(KIT+'/assets/js/utp.js')}"></script></body></html>`;
 const tmp=path.join(require('os').tmpdir(),'utp_overlap_'+process.pid+'.html');fs.writeFileSync(tmp,doc);
 for(const [w,m] of [[1440,false],[390,true]]){const c=await b.newContext({viewport:{width:w,height:900},isMobile:m});const p=await c.newPage();await p.goto(f(tmp));await p.waitForTimeout(700);
  const r1=await p.evaluate(()=>{const out=[];const key=el=>{let e=el,parts=[];for(let i=0;i<3&&e&&e!==document.body;i++){let s=e.tagName.toLowerCase();if(e.className&&typeof e.className=='string'&&e.className.trim())s+='.'+e.className.trim().split(/\s+/)[0];parts.unshift(s);e=e.parentElement;}return parts.join('>');};
  const textRects=el=>{const rs=[];const tw=document.createTreeWalker(el,NodeFilter.SHOW_TEXT);let n;while(n=tw.nextNode()){if(!n.textContent.trim())continue;const rg=document.createRange();rg.selectNodeContents(n);for(const q of rg.getClientRects())if(q.width>2)rs.push(q);}return rs;};
  const hit=(a,q)=>Math.min(a.right,q.right)-Math.max(a.left,q.left)>3&&Math.min(a.bottom,q.bottom)-Math.max(a.top,q.top)>3;
  document.querySelectorAll('body *').forEach(el=>{const er=el.getBoundingClientRect();if(!er.width||!er.height)return;const cs=getComputedStyle(el);
   for(const ps of ['::before','::after']){const s=getComputedStyle(el,ps);if(!s.content||s.content==='none'||s.content==='normal'||s.position!=='absolute'||s.display==='none'||s.visibility==='hidden')continue;
    const W=parseFloat(s.width),H=parseFloat(s.height);if(!(W>6&&H>6)||W>er.width*0.6)continue;
    const bl=parseFloat(cs.borderLeftWidth),bt=parseFloat(cs.borderTopWidth);
    let x=s.left!=='auto'?er.left+bl+parseFloat(s.left):er.right-parseFloat(cs.borderRightWidth)-parseFloat(s.right)-W;
    let y=s.top!=='auto'?er.top+bt+parseFloat(s.top):er.bottom-parseFloat(cs.borderBottomWidth)-parseFloat(s.bottom)-H;
    const a={left:x,right:x+W,top:y,bottom:y+H};
    if(textRects(el).some(q=>hit(a,q)))out.push(ps+' '+key(el)+' | '+el.textContent.trim().slice(0,30));}
   if(cs.position==='absolute'&&el.parentElement&&er.width<200){const par=el.parentElement;const rs=textRects(par).filter(q=>{return true});
    // text of parent that is not inside el
    const tw=document.createTreeWalker(par,NodeFilter.SHOW_TEXT);let n,bad=false;while(n=tw.nextNode()){if(el.contains(n)||!n.textContent.trim())continue;const rg=document.createRange();rg.selectNodeContents(n);for(const q of rg.getClientRects())if(q.width>2&&hit(er,q))bad=true;}
    if(bad&&getComputedStyle(el).opacity!=='0'&&getComputedStyle(el).visibility!=='hidden')out.push('abs '+key(el)+' | '+par.textContent.trim().slice(0,30));}
  });return [...new Set(out)];});
  const r2=await p.evaluate((w)=>{const out=[];const items=[];
  const vis=e=>{for(let x=e;x&&x!==document.body;x=x.parentElement){const s=getComputedStyle(x);if(s.display==='none'||s.visibility==='hidden'||parseFloat(s.opacity)===0&&!x.className.toString().includes('rv'))return false;}return true;};
  const tw=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let n;
  while(n=tw.nextNode()){const el=n.parentElement;if(!n.textContent.trim()||['SCRIPT','STYLE'].includes(el.tagName))continue;if(el.closest('.utp-marquee,.utp-ticker,[aria-hidden=true]'))continue;{const d=el.closest('details:not([open])');if(d&&!el.closest('summary'))continue;}const clips=[];for(let x=el;x&&x!==document.body;x=x.parentElement){const s=getComputedStyle(x);if(s.overflow!=='visible'||s.overflowX!=='visible'||s.overflowY!=='visible'||s.clipPath!=='none')clips.push(x.getBoundingClientRect());}
   const rg=document.createRange();rg.selectNodeContents(n);for(let q of rg.getClientRects()){let L=q.left,R=q.right,T=q.top,B=q.bottom;for(const c of clips){L=Math.max(L,c.left);R=Math.min(R,c.right);T=Math.max(T,c.top);B=Math.min(B,c.bottom);}if(R-L>3&&B-T>3)items.push({q:{left:L,right:R,top:T,bottom:B,height:B-T},el,t:n.textContent.trim().slice(0,25)});}}
  items.sort((a,b)=>a.q.top-b.q.top);
  for(let i=0;i<items.length;i++)for(let j=i+1;j<items.length&&items[j].q.top<items[i].q.bottom;j++){const a=items[i],b2=items[j];if(a.el===b2.el||a.el.contains(b2.el)||b2.el.contains(a.el))continue;
   const ox=Math.min(a.q.right,b2.q.right)-Math.max(a.q.left,b2.q.left),oy=Math.min(a.q.bottom,b2.q.bottom)-Math.max(a.q.top,b2.q.top);
   if(ox>4&&oy>Math.min(a.q.height,b2.q.height)*0.45&&vis(a.el)&&vis(b2.el))out.push('text-overlap: "'+a.t+'" x "'+b2.t+'"');}
  const sw=document.documentElement.scrollWidth;if(sw>w+1)out.push('page-overflow '+sw);
  return [...new Set(out)].slice(0,8);},w);
  for(const x of [...r1.map(s=>'badge-on-text '+s),...r2]){console.log(path.basename(pg)+'@'+w+': '+x);total++;}
  await c.close();}}
console.log('issues: '+total);await b.close();process.exit(total?1:0);})();
