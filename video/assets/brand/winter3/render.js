const {chromium}=require('playwright');const path=require('path');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1080},deviceScaleFactor:2});
for(const v of ['flake','icicle','white','garland']){await p.goto('file://'+path.resolve(__dirname,'av.html')+'?v='+v);await p.waitForTimeout(500);
await p.screenshot({path:path.resolve(__dirname,`kainap_winter_${v}.png`)});}await b.close();})();
