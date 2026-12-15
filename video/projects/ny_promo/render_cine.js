// node render_subs.js stills 1.2,4.8 | node render_subs.js alpha | node render_subs.js green
const {chromium}=require('playwright');const {spawn}=require('child_process');const path=require('path');
const [mode,arg]=process.argv.slice(2);const R=p=>path.resolve(__dirname,p);const T=23.27;
(async()=>{const b=await chromium.launch({args:['--allow-file-access-from-files']});const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+R('cine/cine.html'));await p.evaluate(()=>document.fonts.ready);
const G=mode==='green'||mode==='gstills';if(G) await p.addStyleTag({content:'#st{background:#00FF00}#scrim{display:none}#sub{font-size:52px;line-height:1.35;letter-spacing:.015em;color:#FFF4E6;-webkit-text-stroke:5px #1A0406;paint-order:stroke fill;text-shadow:0 3px 0 #1A0406}#sub *{-webkit-text-stroke:5px #1A0406;paint-order:stroke fill;text-shadow:0 3px 0 #1A0406}.a{font-size:1.32em;color:#E8C99B}'});
if(mode==='stills'||mode==='gstills'){for(const t of arg.split(',')){await p.evaluate(t=>renderAt(t),+t);await p.screenshot({path:R(`build/cstill_${t}.png`),omitBackground:!G})}await b.close();return}
const args=mode==='alpha'?['-c:v','prores_ks','-profile:v','4444','-qscale:v','12','-pix_fmt','yuva444p10le','-vendor','apl0',R('KAINAP_ny_cinema_subs_alpha.mov')]
  :['-c:v','libx264','-crf','16','-pix_fmt','yuv420p',R('KAINAP_ny_cinema_green.mp4')];
const ff=spawn('ffmpeg',['-y','-v','error','-f','image2pipe','-framerate','30','-c:v','png','-i','-',...args],{stdio:['pipe','inherit','inherit']});
for(let i=0;i<Math.ceil(T*30);i++){await p.evaluate(t=>renderAt(t),i/30);const buf=await p.screenshot({type:'png',omitBackground:mode==='alpha'});if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));}
ff.stdin.end();await new Promise(r=>ff.on('close',r));await b.close();console.log('ok',mode)})();
