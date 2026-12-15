// node minimal/render_minimal.js stills 1.5,9 | black   — 1080x1920 30fps, white on black for CapCut Screen/Осветление
const {chromium}=require('playwright');const {spawn}=require('child_process');const path=require('path');
const [mode,arg]=process.argv.slice(2);const R=p=>path.resolve(__dirname,p);const N=698;
(async()=>{const b=await chromium.launch({args:['--allow-file-access-from-files']});const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+R('minimal.html'));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);await p.evaluate(()=>__place());
if(mode==='stills'){for(const t of arg.split(',')){await p.evaluate(t=>renderAt(t),+t);await p.screenshot({path:R(`../build/mn_${t}.png`)})}await b.close();return}
const ff=spawn('ffmpeg',['-y','-v','error','-f','image2pipe','-framerate','30','-c:v','png','-i','-','-r','30','-c:v','libx264','-crf','8','-preset','slow','-tune','animation','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-color_range','tv','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-movflags','+faststart',R('../KAINAP_ny_minimal_screen_1080.mp4')],{stdio:['pipe','inherit','inherit']});
for(let i=0;i<N;i++){await p.evaluate(t=>renderAt(t),i/30);const buf=await p.screenshot({type:'png'});if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));}
ff.stdin.end();await new Promise(r=>ff.on('close',r));await b.close();console.log('ok',mode)})();
