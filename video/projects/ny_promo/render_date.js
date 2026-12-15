// node render_date.js stills 1.5,9 | alpha | black  — ny_promo subs in the exact date-reel (gift_reel/cinema) style, 720x1280 30fps
const {chromium}=require('playwright');const {spawn}=require('child_process');const path=require('path');
const [mode,arg]=process.argv.slice(2);const R=p=>path.resolve(__dirname,p);const N=698;
const SH='0 1px 2px rgba(20,8,4,.45),0 2px 18px rgba(20,6,4,.6)';
const CSS=`#scrim{display:none}#sub{font-size:56px;line-height:1.35;letter-spacing:.015em;color:#FFF4E6;text-shadow:${SH}}.a{font-size:1.32em;color:#E8C99B;text-shadow:${SH}}.q{color:#E8C99B}`;
(async()=>{const b=await chromium.launch({args:['--allow-file-access-from-files']});const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+R('cine/cine.html'));await p.evaluate(()=>document.fonts.ready);await p.addStyleTag({content:CSS+(mode==='black'?'#st{background:#000}#sub,.a{text-shadow:none}':'')});await p.waitForTimeout(200);
if(mode==='stills'){for(const t of arg.split(',')){await p.evaluate(t=>renderAt(t),+t);await p.screenshot({path:R(`build/d_${t}.png`),omitBackground:true})}await b.close();return}
const out=mode==='alpha'?['-c:v','prores_ks','-profile:v','4444','-qscale:v','6','-pix_fmt','yuva444p10le','-vendor','apl0',R('KAINAP_ny_date_style_alpha_1080.mov')]
 :['-c:v','libx264','-crf','8','-preset','slow','-tune','animation','-b:v','0','-pix_fmt','yuv420p','-movflags','+faststart',R('KAINAP_ny_date_style_black_1080.mp4')];
const ff=spawn('ffmpeg',['-y','-v','error','-f','image2pipe','-framerate','30','-c:v','png','-i','-','-r','30',...out],{stdio:['pipe','inherit','inherit']});
for(let i=0;i<N;i++){await p.evaluate(t=>renderAt(t),i/30);const buf=await p.screenshot({type:'png',omitBackground:mode==='alpha'});if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));}
ff.stdin.end();await new Promise(r=>ff.on('close',r));await b.close();console.log('ok',mode)})();
