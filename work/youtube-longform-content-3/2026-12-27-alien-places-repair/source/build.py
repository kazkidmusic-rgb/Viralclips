import run2,skia,numpy as np,cv2,os,shutil
from multiprocessing import Pool
OFF=78;OLD='../f5/fr3';NEW='fr4';F=lambda x:int(np.ceil(x*24-1e-6));K=range(len(run2.SHOTS))
def rn(n,sf):run2.frame(n,sf.getCanvas());return sf.makeImageSnapshot()
def samp(k):
    a,b=F(run2.T0[k]),F(run2.T0[k+1]);o=F(run2.OT0[k]);L=F(run2.OT0[k+1])-o;sf=skia.Surface(1920,1080);m=0
    for i in sorted({0,1,3,L-1}|set(range(6,L,14))):
        if i>=L or i<0:continue
        x=cv2.cvtColor(rn(a+i,sf).toarray(),cv2.COLOR_RGBA2BGR if 0 else cv2.COLOR_BGRA2BGR);y=cv2.imread(f'{OLD}/{o+i+OFF:05d}.jpg');m=max(m,float((abs(cv2.resize(x,(480,270),interpolation=3).astype(int)-cv2.resize(y,(480,270),interpolation=3)).max(2)>24).sum()))
    return k,m,b-a-L
def full(q):
    sf=skia.Surface(1920,1080)
    for n in q:rn(n,sf).save(f'{NEW}/{n+OFF:05d}.jpg',skia.kJPEG,95)
if __name__=='__main__':
    shutil.rmtree(NEW,ignore_errors=True);os.makedirs(NEW)
    with Pool(4) as p:R=p.map(samp,K,chunksize=1)
    ch=[k for k,m,d in R if m>6 or d];print('changed',[(k,m,d) for k,m,d in R if m>0 or d]);print('times',[(k,round(run2.T0[k]+3.25,1)) for k in ch])
    for i in range(OFF):os.link(f'{OLD}/{i:05d}.jpg',f'{NEW}/{i:05d}.jpg')
    N=[]
    for k in K:
        a,b=F(run2.T0[k]),F(run2.T0[k+1]);o=F(run2.OT0[k])
        for n in range(a,b):
            if k in ch or (k-1 in ch and k in run2.TURN and n-a<20):N.append(n)
            else:os.link(f'{OLD}/{n-a+o+OFF:05d}.jpg',f'{NEW}/{n+OFF:05d}.jpg')
    with Pool(4) as p:p.map(full,[N[i:i+48] for i in range(0,len(N),48)],chunksize=1)
    print('redrawn',len(N),'total',len(os.listdir(NEW)),'want',F(run2.END)+OFF)
