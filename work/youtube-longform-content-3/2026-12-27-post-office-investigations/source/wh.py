import run
for x in open('../t.txt').read().split():
    t=float(x)-3.25+1;k=max(i for i,a in enumerate(run.T0[:len(run.NAME)]) if a<=t);print(x,run.NAME[k],round(run.T0[k]+3.25,1),round(run.T0[k+1]+3.25,1))
