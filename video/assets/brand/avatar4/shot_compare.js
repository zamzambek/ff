const {chromium}=require('playwright');const path=require('path');
(async()=>{const b=await chromium.launch({args:['--allow-file-access-from-files']});
const jobs=[['m=profiles&c=4','compare_profiles.png',2560],['m=sizes','compare_small_sizes.png',2000]];
for(const [qs,out,w] of jobs){const p=await b.newPage({viewport:{width:w,height:800}});
await p.goto('file://'+path.resolve(__dirname,'compare.html')+'?'+qs);await p.waitForFunction('window.READY');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
await p.screenshot({path:path.resolve(__dirname,out),fullPage:true});await p.close();console.log(out);}
await b.close();})();
