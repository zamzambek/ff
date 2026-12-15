// node render_motion.js stills 1.2,4.8 | alpha | green   (layout 1080x1920 -> output 720x1280, 30 fps, 698 frames)
const {chromium}=require('playwright');const {spawn}=require('child_process');const path=require('path');
const [mode,arg]=process.argv.slice(2);const R=p=>path.resolve(__dirname,p);const N=698,FPS=30;
const GREEN='#st{background:#00FF00}.plate{display:none}.w,.rule{-webkit-text-stroke:5px #1A0406;paint-order:stroke fill;text-shadow:0 3px 0 #1A0406}.rule{box-shadow:0 2px 0 #1A0406}';
(async()=>{const b=await chromium.launch({args:['--allow-file-access-from-files']});const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+R('motion.html'));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
const G=mode==='green'||mode==='gstills';if(G){await p.addStyleTag({content:GREEN});await p.evaluate(()=>window.GREEN=1)}
if(mode==='stills'||mode==='gstills'){for(const t of arg.split(',')){await p.evaluate(t=>renderAt(t),+t);await p.screenshot({path:R(`../build/m_${t}.png`),omitBackground:!G})}await b.close();return}
const out=mode==='alpha'?['-c:v','prores_ks','-profile:v','4444','-qscale:v','9','-pix_fmt','yuva444p10le','-vendor','apl0',R('../KAINAP_ny_motion_subs_alpha.mov')]
  :['-c:v','libx264','-crf','14','-pix_fmt','yuv420p','-movflags','+faststart',R('../KAINAP_ny_motion_subs_green.mp4')];
const ff=spawn('ffmpeg',['-y','-v','error','-f','image2pipe','-framerate',''+FPS,'-c:v','png','-i','-','-vf','scale=720:1280:flags=lanczos','-r',''+FPS,...out],{stdio:['pipe','inherit','inherit']});
for(let i=0;i<N;i++){await p.evaluate(t=>renderAt(t),i/FPS);const buf=await p.screenshot({type:'png',omitBackground:!G});if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));}
ff.stdin.end();await new Promise(r=>ff.on('close',r));await b.close();console.log('ok',mode)})();
