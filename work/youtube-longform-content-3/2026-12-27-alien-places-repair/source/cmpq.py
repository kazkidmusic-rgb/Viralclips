import run2,cv2,numpy as np,os
F=lambda x:int(np.ceil(x*24-1e-6))
rd=lambda p:cv2.resize(cv2.imread(p),(480,270),interpolation=3).astype(int)
for k in(0,2,59,60,112,42):
    a=F(run2.T0[k]);o=F(run2.OT0[k]);L=F(run2.OT0[k+1])-o
    print(k,[(i,int((abs(rd(f'fr4/{a+i+78:05d}.jpg')-rd(f'../f5/fr3/{o+i+78:05d}.jpg')).max(2)>24).sum())) for i in list(range(0,26,3))+list(range(30,L,12))])
