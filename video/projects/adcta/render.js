const {chromium}=require('playwright');const {spawn}=require('child_process');
(async()=>{const dur=38.465011,only=process.argv[2];
 const b=await chromium.launch();const p=await b.newPage({viewport:{width:1920,height:1080}});
 await p.goto('file://'+process.cwd()+'/cta.html');await p.evaluate(()=>document.fonts.ready);
 if(only){for(const t of only.split(',')){await p.evaluate(t=>renderAt(t),+t);await p.screenshot({path:`/tmp/claude-0/cta_${t}.png`});}await b.close();return;}
 const fps=30,n=Math.round(dur*fps),out='KAINAP_cta_part2_black.mp4';
 const ff=spawn('ffmpeg',['-y','-v','error','-f','image2pipe','-framerate','30','-c:v','png','-i','-','-c:v','libx264','-crf','12','-preset','slow','-pix_fmt','yuv420p','-movflags','+faststart',out],{stdio:['pipe','inherit','inherit']});
 for(let i=0;i<n;i++){const t=i/fps;if(t<28.4){await p.evaluate(t=>renderAt(t),0);}else await p.evaluate(t=>renderAt(t),t);const buf=await p.screenshot({type:'png'});if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));}
 ff.stdin.end();await new Promise(r=>ff.on('close',r));await b.close();console.log(out,n);})();
