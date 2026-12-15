const {chromium}=require('playwright');const path=require('path');
(async()=>{const b=await chromium.launch({args:['--allow-file-access-from-files']});const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+path.resolve(__dirname,'fcmp.html'));
for(const [f,w] of [['inter',500],['inter',600],['manrope',500],['manrope',600],['onest',500],['onest',600],['golos-text',500],['golos-text',600],['montserrat',600]]){
 await p.evaluate(([f,w])=>{const t=document.getElementById('t');t.style.fontFamily=`'${f}'`;t.style.fontWeight=w},[f,w]);
 await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(150);
 await p.screenshot({path:path.resolve(__dirname,`../build/fcmp/${f}_${w}.png`)});}
await b.close()})();
