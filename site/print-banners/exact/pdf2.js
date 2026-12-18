const {chromium}=require('playwright');(async()=>{const [,,file,out,W,H,TW]=process.argv;const b=await chromium.launch();const p=await b.newPage({viewport:{width:+W,height:+H}});
await p.goto('file:///home/claude/banner/'+file);await p.evaluate(()=>document.fonts.ready);
await p.evaluate((TW)=>{const h=document.querySelector('h1');const r=document.createRange();r.selectNodeContents(h);let fs=66;for(let i=0;i<40;i++){h.style.setProperty('font-size',fs+'px');const w=r.getBoundingClientRect().width;if(Math.abs(w-TW)<2)break;fs*=TW/w;}},+TW);
await p.waitForTimeout(300);await p.pdf({path:out,width:W+'px',height:H+'px',printBackground:true,pageRanges:'1'});await b.close()})();
