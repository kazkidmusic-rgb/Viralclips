import run
for x in (336.5,530.7):
    t=x-3.25;k=max(i for i,a in enumerate(run.T0[:len(run.NAME)]) if a<=t);print(x,run.NAME[k],round(run.T0[k]+3.25,1),round(run.T0[k+1]+3.25,1))
