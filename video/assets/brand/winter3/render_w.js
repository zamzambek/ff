const {chromium}=require('playwright');const path=require('path');
const sets={w1:'flake',w2:'flake,snow,ice',w3:'flake,lights',w4:'snow,ice,lights',w5:'flake,snow,ice,lights'};
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1080},deviceScaleFactor:2});
for(const [n,q] of Object.entries(sets)){await p.goto('file://'+path.resolve(__dirname,'av_white.html')+'?p='+q);await p.waitForTimeout(500);
await p.screenshot({path:path.resolve(__dirname,`kainap_white_${n}.png`)});}await b.close();})();
