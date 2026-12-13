// node render_cinema.js stills 3,5.5   |  node render_cinema.js final  |  node render_cinema.js alpha
const {chromium}=require('playwright');const {spawn}=require('child_process');const path=require('path');const fs=require('fs');
const [mode,arg]=process.argv.slice(2); const R=p=>path.resolve(__dirname,p);
const END=JSON.parse(fs.readFileSync(R('cues.js'),'utf8').split('window.END=')[1].replace(/;\s*$/,''));
(async()=>{const b=await chromium.launch({args:['--allow-file-access-from-files']});const p=await b.newPage({viewport:{width:1440,height:1080}});
await p.goto('file://'+R('cinema.html'));await p.evaluate(()=>document.fonts.ready);
const fps=30,n=Math.round(END.total*fps);
let args;
if(mode==='stills'){for(const t of arg.split(',')){await p.evaluate(t=>renderAt(t),+t);await p.screenshot({path:R(`build_still_${t}.png`),omitBackground:true})}await b.close();return}
if(mode==='final') args=['-y','-v','error','-i',R('../src/date_take.mov'),'-f','image2pipe','-framerate','30','-c:v','png','-i','-',
  '-filter_complex',`[0:v]scale=1440:1080:flags=lanczos,fps=30,tpad=stop_mode=clone:stop_duration=6,trim=duration=${END.total},setpts=PTS-STARTPTS[v];[v][1:v]overlay=format=auto,format=yuv420p[o];[0:a]afade=t=out:st=31.0:d=0.8,apad,atrim=duration=${END.total}[a]`,
  '-map','[o]','-map','[a]','-c:v','libx264','-crf','16','-preset','slow','-c:a','aac','-b:a','256k','-movflags','+faststart',R('KAINAP_date_cinema_4x3.mp4')];
else args=['-y','-v','error','-f','image2pipe','-framerate','30','-c:v','png','-i','-','-c:v','prores_ks','-profile:v','4444','-pix_fmt','yuva444p10le','-vendor','apl0',R('KAINAP_date_cinema_subs_alpha.mov')];
const ff=spawn('ffmpeg',args,{stdio:['pipe','inherit','inherit']});
for(let i=0;i<n;i++){await p.evaluate(t=>renderAt(t),i/fps);const buf=await p.screenshot({type:'png',omitBackground:true});if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));}
ff.stdin.end();await new Promise(r=>ff.on('close',r));await b.close();console.log('ok',mode)})();
