const {chromium}=require('playwright');(async()=>{const b=await chromium.launch({args:['--allow-file-access-from-files']});
const p=await b.newPage({viewport:{width:1080,height:1080}});
for(const v of ['clean','3d','ink','winter']){await p.goto('file://'+__dirname+'/av.html?v='+v);await p.waitForTimeout(400);await p.screenshot({path:__dirname+`/kainap_avatar_${v}.png`});}
await b.close()})();
