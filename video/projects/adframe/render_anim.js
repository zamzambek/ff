const {chromium}=require('playwright');const path=require('path');const fs=require('fs');
const FPS=30;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1440},deviceScaleFactor:2});
await p.goto('file://'+path.resolve(__dirname,process.argv[2]||'anim.html'));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(500);
for(const [mode,dur] of [['intro',1.5],['loop',4]]){const dir=path.resolve(__dirname,(process.argv[3]||'fr_')+mode);fs.rmSync(dir,{recursive:true,force:true});fs.mkdirSync(dir);
 const n=Math.round(dur*FPS);for(let i=0;i<n;i++){await p.evaluate(([t,m])=>renderAt(t,m),[i/FPS,mode]);
 await p.screenshot({path:`${dir}/${String(i).padStart(4,'0')}.png`,omitBackground:true});}}
await b.close();})();
