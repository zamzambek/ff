const {chromium}=require('playwright');const path=require('path');
(async()=>{const b=await chromium.launch({args:['--allow-file-access-from-files']});const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+path.resolve(__dirname,'fcmp2.html'));
for(const [f,w] of [['inter-tight',600],['onest',600],['golos-text',600],['inter',600],['inter-tight',500],['onest',500]]){
 await p.evaluate(([f,w])=>{const t=document.getElementById('t');t.style.fontFamily=`'${f}'`;t.style.fontWeight=w},[f,w]);
 await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(150);
 await p.screenshot({path:path.resolve(__dirname,`../build/fcmp/b_${f}_${w}.png`)});}
await b.close()})();
