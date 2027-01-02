import sys,os,run
from run import *
from multiprocessing import Pool
R=[(T0[15],T0[16])]
L=sorted({n for a,b in R for n in range(int(a*24),int(b*24)+2)})
def go(q):
    sf=skia.Surface(W,H)
    for n in q:frame(n,sf.getCanvas());sf.makeImageSnapshot().save(f'fr/{n:05d}.jpg',skia.kJPEG,95)
if __name__=='__main__':
    os.makedirs('fr',exist_ok=True);C=[L[i:i+60] for i in range(0,len(L),60)]
    with Pool(4) as p:p.map(go,C,chunksize=1)
    print(len(L))
