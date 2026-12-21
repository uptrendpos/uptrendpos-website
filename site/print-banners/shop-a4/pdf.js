const {chromium}=require('playwright');(async()=>{const [,,file,out,W,H,pw,ph]=process.argv;const b=await chromium.launch();const p=await b.newPage({viewport:{width:+W,height:+H}});
await p.goto('file://'+__dirname+'/'+file);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
const sc=(parseFloat(pw)/25.4*96)/(+W);
await p.pdf({path:out,width:pw,height:ph,scale:sc,printBackground:true,margin:{top:0,right:0,bottom:0,left:0},pageRanges:'1'});await b.close()})();
