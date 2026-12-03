const {chromium}=require('playwright');const fs=require('fs');const {spawn}=require('child_process');
(async()=>{
 const [part,dur,only]=[process.argv[2],parseFloat(process.argv[3]),process.argv[4]];
 const caps=JSON.parse(fs.readFileSync(`caps_${part}.json`,'utf8'));
 const stt=JSON.parse(fs.readFileSync(`stt_${part}.json`,'utf8')).words.filter(w=>w.type==='word');
 const b=await chromium.launch();const p=await b.newPage({viewport:{width:1920,height:1080}});
 await p.goto('file://'+process.cwd()+'/karaoke.html');await p.evaluate(()=>document.fonts.ready);
 await p.evaluate(([c,s])=>setCaps(c,s),[caps,stt]);
 if(only){for(const t of only.split(',')){await p.evaluate(t=>renderAt(t),+t);await p.screenshot({path:`/tmp/claude-0/kk_${part}_${t}.png`});}await b.close();return;}
 const fps=30,n=Math.round(dur*fps),out=`KAINAP_subs_${part}_karaoke_black.mp4`;
 const ff=spawn('ffmpeg',['-y','-v','error','-f','image2pipe','-framerate','30','-c:v','png','-i','-','-c:v','libx264','-crf','12','-preset','slow','-pix_fmt','yuv420p','-movflags','+faststart',out],{stdio:['pipe','inherit','inherit']});
 for(let i=0;i<n;i++){await p.evaluate(t=>renderAt(t),i/fps);const buf=await p.screenshot({type:'png'});if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));}
 ff.stdin.end();await new Promise(r=>ff.on('close',r));await b.close();console.log(out,n);
})();
