const {chromium}=require('playwright');(async()=>{const [,,src,out,top]=process.argv;const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350},deviceScaleFactor:2});
const fs=require('fs');const d='data:image/png;base64,'+fs.readFileSync(src).toString('base64');
await p.setContent(`<body style="margin:0;width:1080px;height:1350px;display:flex;justify-content:center;background:linear-gradient(180deg,#152f78 0,#152f78 ${top}%,#eef2fa ${top}%)"><img src="${d}" style="height:1350px;display:block"></body>`);
await p.waitForTimeout(300);await p.screenshot({path:out});await b.close()})();
