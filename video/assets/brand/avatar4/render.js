// node render.js v1,v2,... [av.html|white.html] → kainap_avatar_<v>.png 1080×1080
const {chromium}=require('playwright');const path=require('path');
const vs=(process.argv[2]||'deep,night,tunduk,drop,winter,night_winter').split(',');
const page=process.argv[3]||'av.html';
(async()=>{const b=await chromium.launch({args:['--allow-file-access-from-files']});
const p=await b.newPage({viewport:{width:1080,height:1080}});
for(const v of vs){await p.goto('file://'+path.resolve(__dirname,page)+'?v='+v);await p.waitForFunction('window.READY');
await p.screenshot({path:path.resolve(__dirname,v==='mask'?'src/logo_mask_1080.png':`kainap_avatar_${v}.png`)});console.log(v);}
await b.close();})();
