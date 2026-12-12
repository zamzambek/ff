const {chromium}=require('playwright');const path=require('path');
(async()=>{const b=await chromium.launch({args:['--allow-file-access-from-files']});
const set=process.argv[2]||'dark', sfx=set==='dark'?'':'_'+set, cols=set==='dark'?4:3;
const jobs=[[`m=profiles&c=${cols}&set=${set}`,`compare_profiles${sfx}.png`,cols*640],[`m=sizes&set=${set}`,`compare_small_sizes${sfx}.png`,2000]];
for(const [qs,out,w] of jobs){const p=await b.newPage({viewport:{width:w,height:800}});
await p.goto('file://'+path.resolve(__dirname,'compare.html')+'?'+qs);await p.waitForFunction('window.READY');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
await p.screenshot({path:path.resolve(__dirname,out),fullPage:true});await p.close();console.log(out);}
await b.close();})();
