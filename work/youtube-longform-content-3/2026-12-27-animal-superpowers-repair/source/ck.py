import cv2,numpy as np,run,soundfile as sf
from multiprocessing import Pool
rd=lambda n:cv2.resize(cv2.imread(f'all/{n:05d}.jpg',cv2.IMREAD_REDUCED_COLOR_4),(480,270),interpolation=3).astype(int)
R=[(5,6),(15,16),(24,25),(44,45),(48,53),(56,57),(99,100)]
def f(r):
    o=[];p=None;cu={round(t*24) for t in run.T0};st=0
    for n in range(int(run.T0[r[0]]*24)+1,int(run.T0[r[1]]*24)):
        q=rd(n+78)
        if p is not None:
            d=abs(q-p);m=d.mean();st=st+1 if (d>6).mean()<.0006 else 0
            if m>14 and min(abs(n-c) for c in cu)>1:o.append(('jump',round(n/24+3.25,2),round(m,1)))
            if st==14:o.append(('still from',round(n/24+3.25-.6,2)))
        p=q
    return o
if __name__=='__main__':
    print(Pool(4).map(f,R))
    a,sr=sf.read('mix4.wav');b,_=sf.read('../s2/mix4.wav');print('len',len(a)==len(b));w=sr*2;print('sound differs in s:',[i*2 for i in range(len(a)//w) if abs(a[i*w:i*w+w]-b[i*w:i*w+w]).max()>.05])
