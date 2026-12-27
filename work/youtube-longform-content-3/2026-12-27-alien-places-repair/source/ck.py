import cv2,numpy as np,run2 as run
from multiprocessing import Pool
rd=lambda n:cv2.resize(cv2.imread(f'fr4/{n:05d}.jpg',cv2.IMREAD_REDUCED_COLOR_4),(480,270),interpolation=3).astype(int)
cu={round(t*24) for t in run.T0}|{int(np.ceil(t*24-1e-6)) for t in run.T0}
def f(a):
    o=[];p=None;st=0
    for n in range(a,min(a+330,16158-78)):
        q=rd(n+78)
        if p is not None:
            d=abs(q-p);m=d.mean();st=st+1 if (d>6).mean()<.0006 else 0
            if m>14 and min(abs(n-c) for c in cu)>18:o.append(('jump',round(n/24+3.25,2),int(m)))
            if st==20:o.append(('still from',round(n/24+3.25-.8,2)))
        p=q
    return o
if __name__=='__main__':print([x for y in Pool(4).map(f,range(0,16080,329),chunksize=1) for x in y])
