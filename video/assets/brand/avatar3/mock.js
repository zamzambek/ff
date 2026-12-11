const {chromium}=require('playwright');(async()=>{const b=await chromium.launch({args:['--allow-file-access-from-files']});
const p=await b.newPage({viewport:{width:1170,height:1500}});
for(const v of ['3d','winter']){await p.goto('file://'+__dirname+'/mock.html?v='+v);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(500);await p.screenshot({path:__dirname+`/mock_profile_${v}.png`,fullPage:true});}
await b.close()})();
