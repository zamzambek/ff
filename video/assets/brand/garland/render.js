const {chromium}=require('playwright');const path=require('path');
const sets={g1:'pal=multi&bg=navy&o=bokeh',g2:'pal=warm&bg=night&o=bokeh',g3:'pal=multi&bg=navy&o=snow',g4:'pal=brand&bg=brand&o=',g5:'pal=multi&bg=navy&o=flake,bokeh',g6:'pal=warm&bg=night&o=snow,bokeh'};
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1080},deviceScaleFactor:2});
for(const [n,qq] of Object.entries(sets)){await p.goto('file://'+path.resolve(__dirname,'g.html')+'?'+qq);await p.waitForTimeout(500);
await p.screenshot({path:path.resolve(__dirname,`kainap_garland_${n}.png`)});}await b.close();})();
