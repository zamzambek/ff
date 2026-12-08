const {chromium}=require('playwright');(async()=>{const b=await chromium.launch({args:['--allow-file-access-from-files']});
const p=await b.newPage({viewport:{width:1920,height:1080},deviceScaleFactor:2});
for(const l of ['ru','ky']){await p.goto('file://'+__dirname+'/slide.html?l='+l);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(400);await p.screenshot({path:__dirname+`/KAINAP_meme_slide_${l}.png`});}
await b.close()})();
