const {chromium}=require('playwright');const {spawn}=require('child_process');
(async()=>{const A=7.4,B=18.85,only=process.argv[2];
 const b=await chromium.launch();const p=await b.newPage({viewport:{width:1920,height:1080},deviceScaleFactor:only?1:2});
 await p.goto('file://'+process.cwd()+'/side.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
 if(only){for(const t of only.split(',')){await p.evaluate(t=>renderAt(t),+t);await p.screenshot({path:`/tmp/claude-0/ps_${t}.png`});}await b.close();return;}
 const fps=30,i0=Math.round(A*fps),i1=Math.round(B*fps),out='KAINAP_problem_part1_side_black_4K.mp4';
 const ff=spawn('ffmpeg',['-y','-v','error','-f','image2pipe','-framerate','30','-c:v','png','-i','-','-c:v','libx264','-crf','14','-preset','medium','-pix_fmt','yuv420p','-movflags','+faststart',out],{stdio:['pipe','inherit','inherit']});
 for(let i=i0;i<i1;i++){await p.evaluate(t=>renderAt(t),i/fps);const buf=await p.screenshot({type:'png'});if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));}
 ff.stdin.end();await new Promise(r=>ff.on('close',r));await b.close();console.log(out,i1-i0,(i0/fps).toFixed(3));})();
