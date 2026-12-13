// node render_vhs.js subs|hud green|black → KAINAP_date_VHS_<mode>_<bg>.mp4 (1920×1440, 30 к/с, 31.17 с)
const {chromium}=require('playwright');const {spawn}=require('child_process');const path=require('path');
const [mode='subs',bg='green',still]=process.argv.slice(2);
(async()=>{const b=await chromium.launch({args:['--allow-file-access-from-files']});const p=await b.newPage({viewport:{width:1920,height:1440}});
await p.goto('file://'+path.resolve(__dirname,'vhs.html')+'?m='+mode);await p.evaluate(()=>document.fonts.ready);
await p.addStyleTag({content:`#st{background:${bg==='green'?'#00FF00':'#000'}}`});
if(still){for(const t of still.split(',')){await p.evaluate(t=>renderAt(t),+t);await p.screenshot({path:path.resolve(__dirname,`still_${mode}_${t}.png`)})}await b.close();return}
const out=path.resolve(__dirname,`KAINAP_date_VHS_${mode}_${bg}.mp4`);
const ff=spawn('ffmpeg',['-y','-v','error','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-crf','14','-pix_fmt','yuv420p',out],{stdio:['pipe','inherit','inherit']});
const n=Math.ceil(31.17*30);
for(let i=0;i<n;i++){await p.evaluate(t=>renderAt(t),i/30);const buf=await p.screenshot({type:'jpeg',quality:96});if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));}
ff.stdin.end();await new Promise(r=>ff.on('close',r));await b.close();console.log(out)})();
