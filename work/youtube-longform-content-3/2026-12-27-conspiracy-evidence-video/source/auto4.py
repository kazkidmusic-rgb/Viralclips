"""finds the start of every label on 4 cores -> auto.pkl"""
import sys,pickle,subprocess,run as R,sfx,base,w,x,b1,b2,b3
M=[base,w,x,b1,b2,b3]
if len(sys.argv)>1:pickle.dump(sfx.auto(R.SHOTS,R.T0,M,R.CARDS,int(sys.argv[1]))[1],open(f'auto{sys.argv[1]}.part','wb'))
else:
    P=[subprocess.Popen([sys.executable,'auto4.py',str(i)]) for i in range(4)];assert all(p.wait()==0 for p in P);seen={}
    for i in range(4):seen.update(pickle.load(open(f'auto{i}.part','rb')))
    C=[(t+.02,'pop',.8,max(-1,min(1,p)),(0,2,-2,4)[i%4]) for i,(t,p) in enumerate(sorted(seen.values()))]
    for q in R.CARDS:a=R.T0[q];C+=[(a+.42,'stamp',1.,-.4,0),(a+.86,'shutter',.9,.4,0),(a+1.0,'swish',.55,-.5,0)]
    pickle.dump(C,open('auto.pkl','wb'));print(len(seen),'labels')
