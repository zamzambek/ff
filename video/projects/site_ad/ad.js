(function(){
const T=window.TIMINGS, seg={}; T.segments.forEach(s=>seg[s.id]=s);
function at(spec){ if(typeof spec==='number') return spec;
  const m=String(spec).trim().match(/^([a-z0-9_]+)(\$)?(?:#(\d+))?(?:@([\d.]+))?([+-][\d.]+)?$/i);
  const s=seg[m[1]]; let t=s.start; if(m[2]) t=s.end; if(m[3]!=null) t=s.words[Math.min(+m[3],s.words.length-1)].start;
  if(m[4]!=null) t=s.start+parseFloat(m[4])*(s.end-s.start); if(m[5]) t+=parseFloat(m[5]); return t; }
const $=id=>document.getElementById(id);
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));
const ss=x=>{x=cl(x);return x*x*x*(x*(x*6-15)+10)};
const eo=x=>1-Math.pow(1-cl(x),4);
function keys(t,ks){const v={...ks[0][1]};for(let i=1;i<ks.length;i++){const [kt,kv,du=1.0]=ks[i];const k=at(kt);if(t<k)break;const u=ss((t-k)/du);for(const p in kv){v[p]=v[p]+(kv[p]-v[p])*u;}}return v;}
const k=600/1206;
const vis=(id,on)=>{$(id).style.display=on?'block':'none';};
const L={open:[0,at('s2')-0.1],w1:[at('s2')-0.1,at('s3')-0.1],lbv:[at('s3')-0.1,at('s4')-0.1],w2:[at('s4')-0.1,at('s5')-0.1],end:[at('s5')-0.1,1e9]};
const XF=0.4;
function lw(t,[a,b]){ if(t<a-XF/2||t>b+XF/2) return 0; return Math.min(a<=0?1:ss((t-a+XF/2)/XF),1-ss((t-b+XF/2)/XF)); }

const ITEMS=[
 ['o1','s1#0-0.1',L.open[1],'up',.7],['o2','s1#4-0.15',L.open[1],'zoom',.8],['o3','s1#5-0.05',L.open[1],'up',.7],
 ['h1','s2-0.05','s2#8-0.25','up',.6],['h2','s2#8-0.15',L.w1[1],'up',.6],
 ['res','s2#8-0.1',L.w1[1],'riseBig',.7],
 ['h3','s3-0.05',L.lbv[1],'up',.6],['lgc','s3#6-0.2',L.lbv[1],'up',.5],
 ['h4','s4-0.05',L.w2[1],'up',.6],['waB','s4#2-0.1',L.w2[1],'rise',.6],
 ['e1',L.end[0]+0.05,null,'zoom',.8],['e2','s5#0+0.3',null,'track',1.0],['e3','s5#0+0.6',null,'up',.7],['e4','s5#0+0.9',null,'rise',.7],
];
const items=ITEMS.map(([id,a,b,anim,du])=>({el:$(id),a:at(a),b:b==null?1e9:at(b),anim,du}));
function renderItem(it,t){
  const el=it.el; if(t<it.a-0.01||t>it.b+0.4){el.style.opacity=0;el.style.visibility='hidden';return;}
  el.style.visibility='visible';
  const u=(t-it.a)/it.du, o=ss((t-it.b)/0.35);
  let tf='',op=1;
  switch(it.anim){
    case 'up': op=eo(u); tf=`translateY(${(1-eo(u))*40}px)`; break;
    case 'rise': op=eo(u); tf=`translateY(${(1-eo(u))*70}px) scale(${0.97+0.03*eo(u)})`; break;
    case 'riseBig': op=eo(u*1.3); tf=`translateY(${(1-eo(u))*260}px) scale(${0.94+0.06*eo(u)})`; break;
    case 'zoom': op=eo(u); tf=`scale(${0.92+0.08*eo(u)})`; el.style.filter=u<1?`blur(${(1-eo(u))*10}px)`:'none'; break;
    case 'track': op=eo(u); el.style.letterSpacing=(16+(1-eo(u))*20)+'px'; break;
  }
  if(o>0){op*=1-o;tf+=` translateY(${-24*o}px)`;}
  el.style.opacity=op; el.style.transform=tf;
}

const SCREENS=[
 [L.w1[0],'sT',[[0,{y:0}],['s2',{y:200},2.5]]],
 ['s2#5-0.15','sQ',[[0,{y:300}]]],
 [L.w2[0],'sC',[[0,{y:2800}],['s4',{y:3008},2.5]]],
];
const scr={}; ['sA','sR','sT','sQ','sC'].forEach(id=>{scr[id]={el:$(id),pg:$(id).querySelector('.pg')}});
function renderScreens(t){
  let cur=0; SCREENS.forEach((s,i)=>{ if(t>=at(s[0])) cur=i; });
  Object.values(scr).forEach(o=>o.el.style.display='none');
  const show=(i,x)=>{const [t0,id,ks]=SCREENS[i];const o=scr[id];o.el.style.display='block';o.el.style.zIndex=i;o.el.style.transform=`translateX(${x}px)`;o.el.style.opacity=1;
    o.pg.style.transform=`translateY(${-keys(t,ks).y*k}px) scale(${k})`;};
  const u=ss((t-at(SCREENS[cur][0]))/0.5);
  if(cur>0&&u<1) show(cur-1,-150*u);
  show(cur,cur===0||cur===2?0:(1-u)*600);
}
const PH0={x:540,y:1200,s:.9,rx:0,ry:0,rz:0};
const PHK=[
 [0,{x:540,y:1500,s:.82,rx:12,ry:0,rz:0}],
 [L.w1[0],{...PH0},.9],
 ['s2#2',{x:540,y:1200,s:.9,rx:0,ry:7,rz:0},1.5],
 ['s2#8-0.15',{x:540,y:1310,s:.78,rx:10,ry:0,rz:0},.7],
 [L.w2[0]-0.25,{x:540,y:1450,s:.82,rx:12,ry:0,rz:0},.05],
 [L.w2[0],{x:540,y:1150,s:.86,rx:0,ry:-5,rz:0},.9],
];
const SEQ={lb:{dir:'vid/intro/',n:117,img:$('lbImg')}};
function setFrame(o,i){i=Math.max(0,Math.min(o.n-1,Math.floor(i)));const src=o.dir+String(i).padStart(3,'0')+'.jpg';if(o.cur===src)return null;o.cur=src;o.img.src=src;return o.img.decode().catch(()=>{});}
$('laptop').style.display='none';

function render(t){
  const waits=[];
  $('au1').style.transform=`translate(${-300+Math.sin(t*.35)*220}px,${-100+Math.cos(t*.28)*200}px)`;
  $('au2').style.transform=`translate(${450+Math.cos(t*.3)*200}px,${700+Math.sin(t*.24)*220}px)`;
  $('au3').style.transform=`translate(${-100+Math.sin(t*.22+1)*240}px,${1300+Math.cos(t*.31)*200}px)`;
  $('sheen').style.transform=`translateX(${((t*90)%2600)-1300}px)`;

  let w=lw(t,L.open); vis('open',w>0); $('open').style.opacity=w;
  const wd=Math.max(lw(t,L.w1),lw(t,L.w2));
  $('world').style.display=wd>0?'block':'none'; $('world').style.opacity=wd;
  if(wd>0){
    const p=keys(t,PHK); const fl=Math.sin(t*1.1)*5;
    $('phone').style.transform=`translate(${p.x-318}px,${p.y-670+fl}px) rotateX(${p.rx}deg) rotateY(${p.ry}deg) rotateZ(${p.rz}deg) scale(${p.s})`;
    renderScreens(t);
    const tapA=at('s2#6')-0.05;
    $('o1v').className='opt'+(t>=tapA+0.1?' sel':''); $('o2v').style.display='block';
    const tap=$('tap'); if(t>=tapA&&t<tapA+0.6){const u=(t-tapA)/0.6;tap.style.left='300px';tap.style.top=((1360-300)*k)+'px';tap.style.opacity=Math.sin(Math.PI*u)*0.9;tap.style.transform=`scale(${0.6+0.5*eo(u)})`;} else tap.style.opacity=0;
  }
  const rv=eo((t-at('s2#8'))/0.9);
  $('scN').textContent=Math.round(11*rv); $('ringTx').textContent=Math.round(92*rv)+'%'; $('ringArc').setAttribute('stroke-dashoffset',263.9*(1-0.92*rv));
  ['r1','r2','r3'].forEach((id,i)=>{const v=eo((t-at('s2#8')-0.2-i*0.12)/0.5);$(id).style.opacity=v;$(id).style.transform=`translateY(${(1-v)*16}px)`;});
  const ex=eo((t-at('s2#9')+0.05)/0.6); $('ex').style.opacity=ex; $('ex').style.maxHeight=(ex*260)+'px'; $('ex').style.padding=`${22*ex}px 26px`; $('ex').style.marginTop=(16*ex)+'px';

  w=lw(t,L.lbv); vis('lbv',w>0); $('lbv').style.opacity=w;
  if(w>0){ const u=t-L.lbv[0]; const f=setFrame(SEQ.lb,Math.max(0,u)*30*0.85); if(f) waits.push(f);
    $('lbImg').style.left=`${-70-u*12}px`; $('lbImg').style.transformOrigin='0 0'; $('lbImg').style.transform=`scale(${1.06+u*0.01})`;
    $('lbFrame').style.transform=`translateY(${(1-eo(u/0.8))*50}px) scale(${0.97+0.03*eo(u/0.8)})`;
    const on=(id,v)=>{$(id).className='chip'+(v?' on':'');};
    on('chK',t>=at('s3#6')-0.05); on('chR',t>=at('s3#8')-0.05); }
  w=lw(t,L.end); vis('end',w>0); $('end').style.opacity=w;

  items.forEach(it=>renderItem(it,t));
  return waits.length?Promise.all(waits):null;
}
window.renderAt=render;
window.collectEvents=function(){
  const sfx=[]; const add=(name,spec)=>sfx.push({t:+at(spec).toFixed(3),name});
  add('softpop','s1#4'); add('swoosh',L.w1[0]-0.15); add('swoosh','s2#5-0.25'); add('tick','s2#6-0.05'); add('ding','s2#8+0.2');
  add('swoosh',L.lbv[0]-0.15); add('softpop','s3#6'); add('softpop','s3#8');
  add('swoosh',L.w2[0]-0.15); add('softpop','s4#2'); add('swoosh',L.end[0]-0.15); add('ding','s5#0+0.3');
  return {pops:[],whooshes:[],sfx,total:T.total};
};
window.ENGINE_READY=true;
const q=new URLSearchParams(location.search); render(q.has('t')?parseFloat(q.get('t')):0);
})();
