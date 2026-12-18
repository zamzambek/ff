const {chromium}=require('playwright');const path=require('path');
const L=[['sale','01_aksiya_40'],['trophy','02_natyizhalar'],['message-square-quote','03_pikirler'],['list-checks','04_programma'],['circle-play','05_akysyz_sabak'],['graduation-cap','06_mugalimder'],['info','07_biz_zhonundo'],['send','08_kattaluu']];
(async()=>{const b=await chromium.launch({args:['--allow-file-access-from-files']});const p=await b.newPage({viewport:{width:1080,height:1080}});
await p.goto('file://'+path.resolve(__dirname,'covers.html'));
for(const [n,f] of L){await p.evaluate(n=>show(n),n);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(150);await p.screenshot({path:path.resolve(__dirname,f+'.png')})}
await b.close()})();
