import cv2,numpy as np,run2,sys
from multiprocessing import Pool
def rd(n):return cv2.resize(cv2.imread(f'fr2/{n:05d}.jpg',cv2.IMREAD_REDUCED_COLOR_4),(480,270),interpolation=3).astype(np.int16)
def blk(a):
    p=None;o=[]
    for n in range(a-1 if a else 0,min(a+400,15876)):
        f=rd(n)
        if p is not None:d=abs(f-p);o.append((n,d.mean(),(d>6).mean()))
        p=f
    return o
if __name__=='__main__':
    with Pool(4) as p:D=[x for b in p.map(blk,range(0,15876,400)) for x in b]
    N=np.array([d[0] for d in D]);M=np.array([d[1] for d in D]);C=np.array([d[2] for d in D]);T0=run2.T0;cu=np.array([round(t*24) for t in T0]);name=lambda n:sum(n/24>=t-1e-6 for t in T0)-1
    st=C<.0006;i=0
    while i<len(st):
        if st[i]:
            j=i
            while j<len(st) and st[j]:j+=1
            if j-i>=8:print('still',round(N[i]/24,2),round((j-i)/24,2),'s shot',name(N[i]))
            i=j
        else:i+=1
    for k in range(3,len(M)-3):
        m=np.median(M[max(0,k-5):k+6])
        if M[k]>3*m+4 and min(abs(cu-N[k]))>1:print('jump',round(N[k]/24,2),'shot',name(N[k]),round(M[k],1),round(m,1))
