const {chromium}=require('playwright');(async()=>{const [,,f,o,s]=process.argv;const b=await chromium.launch();const p=await b.newPage({viewport:{width:966,height:966},deviceScaleFactor:+s});
await p.goto('file:///home/claude/banner/'+f);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(400);
console.log(JSON.stringify(await p.evaluate(()=>[...document.querySelectorAll('.row,.hero,.ft,.tr')].map(c=>{const r=c.getBoundingClientRect();const o=[];c.querySelectorAll('*').forEach(e=>{const q=e.getBoundingClientRect();if(q.width&&(q.left<r.left-1||q.right>r.right+1))o.push(e.className+':'+e.textContent.slice(0,15))});return o}).flat())));
await p.screenshot({path:o});await b.close()})();
