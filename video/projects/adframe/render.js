const {chromium}=require('playwright');const path=require('path');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1440},deviceScaleFactor:2});
for(const m of ['frame','text']){await p.goto('file://'+path.resolve(__dirname,'frame.html')+'#'+m);await p.evaluate(()=>document.fonts.ready);await p.evaluate(m=>document.body.className=m,m);await p.waitForTimeout(300);
await p.screenshot({path:path.resolve(__dirname,`KAINAP_3x4_${m}.png`),omitBackground:true});}
await b.close();})();
