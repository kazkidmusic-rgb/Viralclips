import cv2,numpy as np
from scenes import *
# sudden jumps outside the cuts
p=None;D=[]
for n in range(718):
    f=cv2.resize(cv2.imread(f'fr/{n:04d}.jpg'),(480,270)).astype(float);D.append(0 if p is None else abs(f-p).mean());p=f
D=np.array(D);cuts=[round(c*24) for c in CUT];
for n in range(3,715):
    m=np.median(D[max(0,n-5):n+6]);
    if D[n]>2.2*m+1.2 and min(abs(n-c) for c in cuts)>9:print('jump',n,round(D[n],1),round(m,1))
# feet, tank, lengths
s=S5(2.4);A=s.a;F=np.array([[f['ft'][k][0] for k in range(4)] for f in A.F]);lift=np.array([[f['ft'][k][1] for k in range(4)] for f in A.F]);sl=[abs(F[i+1,k,0]-F[i,k,0]) for i in range(len(F)-1) for k in range(4) if lift[i,k]==0 and lift[i+1,k]==0];print('planted foot slide px max',max(sl),len(sl))
o=S3(2.4).o;ln_=[np.linalg.norm(np.diff(f['arms'],axis=1),axis=2).sum(1) for f in o.F];print('arm length change',np.ptp(ln_,axis=0).max())
d=S1(3).d;h=[f['hair']-f['p'] for f in d.F];print('hair tip movement vs body px',np.ptp([(np.linalg.inv(f['M'])@(f['hair'][4,-1]-f['p'])) for f in d.F],axis=0).round(1));print('arms max speed',max(np.linalg.norm(o.F[i+1]['arms']-o.F[i]['arms'],axis=2).max() for i in range(50)).round(1))
