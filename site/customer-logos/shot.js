const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:640,height:1120}});
await p.goto('file:///home/claude/logos/lock.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
for(const n of ['me','ib','sa','ch'])await p.locator('#'+n).screenshot({path:'l_'+n+'.png'});
console.log(await p.evaluate(()=>[...document.querySelectorAll('.c')].map(c=>c.id+' '+[...c.children].map(e=>{const r=e.getBoundingClientRect();return Math.round(r.left)+'-'+Math.round(r.right)+'/'+Math.round(r.height)}).join(' | ')).join('\n')));
await b.close()})();
