const {chromium}=require('playwright');const path=require('path');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1080},deviceScaleFactor:2});
await p.goto('file://'+path.resolve(__dirname,process.argv[2]||'knit.html'));await p.waitForTimeout(600);
await p.screenshot({path:path.resolve(__dirname,process.argv[3]||'kainap_avatar_knit.png')});await b.close();})();
