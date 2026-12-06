import numpy as np
from PIL import Image
S='screens/phone/'
def g(n): return Image.open(S+n+'.png').convert('RGB')
def find(prev, nxt, top, pb, nb):
    P=np.asarray(prev.convert('L'),np.float32)[pb[0]:pb[1]]
    N=np.asarray(nxt.convert('L'),np.float32)[nb[0]:nb[0]+160]
    best=(1e18,None)
    for y in range(0,P.shape[0]-N.shape[0]):
        d=((P[y:y+N.shape[0]]-N)**2).mean()
        if d<best[0]: best=(d,y)
    return best
def chain(names, bands, out):
    imgs=[g(n) for n in names]
    pieces=[]; y=0; offs=[]
    canvas_parts=[]
    cur=imgs[0].crop((0,bands[0][0],1206,bands[0][1])); total=cur
    for i in range(1,len(imgs)):
        d,yy=find(imgs[i-1],imgs[i],None,bands[i-1],bands[i])
        print(names[i-1],'->',names[i],'diff',round(d,1),'at',yy)
        if d<300:
            # overlap: keep prev up to yy, then next band
            keep = total.height-( (bands[i-1][1]-bands[i-1][0]) - yy)
            nxt=imgs[i].crop((0,bands[i][0],1206,bands[i][1]))
            new=Image.new('RGB',(1206,keep+nxt.height)); new.paste(total.crop((0,0,1206,keep)),(0,0)); new.paste(nxt,(0,keep)); total=new
        else:
            nxt=imgs[i].crop((0,bands[i][0],1206,bands[i][1]))
            new=Image.new('RGB',(1206,total.height+nxt.height),(243,242,238)); new.paste(total,(0,0)); new.paste(nxt,(0,total.height)); total=new
    total.save(out); print(out,total.size)
chain(['01_hero','02_stats','03_lightboard'],[(380,2229),(380,2229),(380,2229)],'img/pageA.png')
chain(['05_founder','06_photos','07_contact'],[(380,2150),(420,2229),(380,2050)],'img/pageC.png')
chain(['08_q1','09_q2'],[(380,2040),(380,2040)],'img/pageQ1.png')
chain(['10_q6','11_q8'],[(380,2040),(380,2040)],'img/pageQ2.png')
g('04_tests').crop((0,380,1206,2229)).save('img/tests.png')
g('05_founder').crop((0,184,1206,380)).save('img/header.png')
g('08_q1').crop((0,2045,1206,2300)).save('img/qbar.png')
g('01_hero').crop((0,380,1206,1250)).save('img/hero_photo.png')
