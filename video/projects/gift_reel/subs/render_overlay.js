const {chromium}=require('playwright');const {spawn}=require('child_process');const path=require('path');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1920,height:1440}});
await p.goto('file://'+path.resolve(__dirname,'overlay.html'));await p.evaluate(()=>document.fonts.ready);
const fps=30,T=31.17,n=Math.ceil(T*fps);
const ff=spawn('ffmpeg',['-y','-v','error','-f','image2pipe','-framerate','30','-c:v','png','-i','-',
 '-c:v','prores_ks','-profile:v','4444','-pix_fmt','yuva444p10le','-vendor','apl0',path.resolve(__dirname,'KAINAP_gift_subs_alpha.mov')],{stdio:['pipe','inherit','inherit']});
for(let i=0;i<n;i++){await p.evaluate(t=>window.renderAt(t),i/fps);
 const buf=await p.screenshot({type:'png',omitBackground:true}); if(!ff.stdin.write(buf)) await new Promise(r=>ff.stdin.once('drain',r));}
ff.stdin.end();await new Promise(r=>ff.on('close',r));await b.close();})();
