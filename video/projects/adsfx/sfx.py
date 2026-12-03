import sys, wave, numpy as np
sys.path.insert(0,'../../tools')
from mix import SR, sfx_clip, whoosh, add, curious_bed2, ambient_pad, lowpass_fft
rng=np.random.default_rng(11)
def w(name): return sfx_clip(name,rng).astype(np.float32)
def marker(d=0.45):          # шорох маркера
    L=int(SR*d);x=rng.standard_normal(L).astype(np.float32);tt=np.arange(L)/SR
    bp=np.convolve(x,np.ones(5)/5,'same')-np.convolve(x,np.ones(40)/40,'same')
    am=0.6+0.4*np.abs(np.sin(2*np.pi*9*tt))
    return bp*am*np.minimum(1,tt/0.03)*np.minimum(1,(d-tt)/0.08)*0.18
def click():
    L=int(SR*0.04);tt=np.arange(L)/SR
    return (np.sin(2*np.pi*1800*tt)*np.exp(-tt*220)*0.25+rng.standard_normal(L)*np.exp(-tt*500)*0.08).astype(np.float32)
def ok():                    # «правильно»: два коротких высоких тона
    out=np.zeros(int(SR*0.35),np.float32)
    for st,fr in ((0,1318.5),(0.08,1975.5)):
        L=int(SR*0.25);tt=np.arange(L)/SR;add(out,(np.sin(2*np.pi*fr*tt)*np.exp(-tt*14)*0.09).astype(np.float32),st)
    return out
def thud():
    L=int(SR*0.6);tt=np.arange(L)/SR
    return (np.sin(2*np.pi*np.cumsum(70+50*np.exp(-tt*25))/SR)*np.exp(-tt*9)*0.55+rng.standard_normal(L)*np.exp(-tt*40)*0.05).astype(np.float32)
def big_whoosh():
    L=int(SR*0.5);x=rng.standard_normal(L).astype(np.float32);tt=np.arange(L)/SR
    lo=np.convolve(x,np.ones(30)/30,'same');hi=np.convolve(x,np.ones(4)/4,'same');m=tt/0.5
    return ((lo*(1-m)+hi*m*0.6)*np.sin(np.pi*m)**1.5*0.35).astype(np.float32)
SP={'pop':lambda:w('softpop')*1.8,'whoosh':lambda:whoosh(rng)*2.2,'swoosh':lambda:w('swoosh'),'bigwhoosh':big_whoosh,'ding':lambda:w('ding')*0.8,
    'tickroll':lambda:w('tickroll')*1.3,'buzz':lambda:w('buzz')*1.2,'boom':lambda:w('boom')*0.7,'riser':lambda:w('riser')*0.6,'marker':marker,'click':click,'ok':ok,'thud':thud,'tick':lambda:w('tick')}
EV={
'part1':[(7.38,'bigwhoosh'),(7.45,'pop'),(7.57,'pop'),(8.1,'pop'),
  *[(7.6+i*0.065,'tick') for i in range(20)],
  (9.1,'swoosh'),(9.72,'ding'),(10.3,'whoosh'),(12.4,'swoosh'),(12.6,'pop'),(13.22,'pop'),(13.82,'pop'),
  (14.25,'marker'),(15.12,'buzz'),(16.45,'whoosh'),(17.25,'ok'),(16.6,'thud'),(17.72,'swoosh'),(18.05,'boom'),(18.12,'click'),(18.5,'whoosh')],
'part2':[(0.0,'bigwhoosh'),(1.08,'marker'),(1.45,'marker'),(1.95,'whoosh'),(2.55,'marker'),(2.9,'pop'),(2.95,'ding'),(3.2,'swoosh'),
  (3.78,'bigwhoosh'),(4.42,'tickroll'),(5.35,'boom'),(5.36,'ding'),(6.5,'swoosh'),(6.62,'thud'),(6.64,'pop'),(7.35,'whoosh'),
  (11.55,'bigwhoosh'),(11.7,'swoosh'),(11.95,'pop'),(12.3,'pop'),(12.8,'pop'),(13.3,'click'),(13.55,'whoosh'),
  (14.6,'pop'),(15.25,'pop'),(16.05,'pop'),(17.4,'pop'),(18.75,'whoosh'),(19.05,'pop'),(19.3,'pop'),
  (19.85,'ok'),(20.55,'ok'),(21.35,'ok'),(22.1,'ok'),(22.85,'ok'),(20.8,'pop'),(21.6,'pop'),(22.2,'pop'),(23.0,'riser'),(23.98,'ding'),(24.1,'bigwhoosh'),
  (28.55,'marker'),(28.95,'pop'),(30.8,'pop'),(32.38,'pop'),(36.05,'pop'),(36.1,'ding')]}
DUR={'part1':30.016667,'part2':38.465011}
def write(p,x):
    x=np.clip(x,-1,1);h=(x*32767).astype(np.int16)
    with wave.open(p,'w') as f:f.setnchannels(1);f.setsampwidth(2);f.setframerate(SR);f.writeframes(h.tobytes())
for part,ev in EV.items():
    n=int(DUR[part]*SR)+SR//2;fx=np.zeros(n,np.float32)
    for t,name in ev: add(fx,SP[name](),t)
    fx*=0.8/np.max(np.abs(fx))
    mus=curious_bed2(n,np.random.default_rng(3),bpm=96,drums_from=0)[:n]
    mus=mus/np.max(np.abs(mus))*0.2
    L=int(SR*1.0);mus[:L]*=np.linspace(0,1,L);mus[-L:]*=np.linspace(1,0,L)
    write(f'sfx_{part}.wav',fx);write(f'music_{part}.wav',mus)
    print(part,'peak fx',np.max(np.abs(fx)))
