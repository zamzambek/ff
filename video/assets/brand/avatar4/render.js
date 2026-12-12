// node render.js [v1,v2,...] → kainap_avatar_<v>.png 1080×1080
const {chromium}=require('playwright');const path=require('path');
const vs=(process.argv[2]||'deep,tunduk,drop,winter,drop_winter').split(',');
(async()=>{const b=await chromium.launch({args:['--allow-file-access-from-files']});
const p=await b.newPage({viewport:{width:1080,height:1080}});
for(const v of vs){await p.goto('file://'+path.resolve(__dirname,'av.html')+'?v='+v);await p.waitForFunction('window.READY');
await p.screenshot({path:path.resolve(__dirname,v==='mask'?'src/logo_mask_1080.png':`kainap_avatar_${v}.png`)});console.log(v);}
await b.close();})();
