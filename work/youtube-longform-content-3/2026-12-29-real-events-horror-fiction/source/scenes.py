import json,run
L='Claude looked at enlarged stills and the overview of the export';N={n:dict(none='no measured support or grip in this scene; checked by eye only',looked=L) for n in run.NAME}
D=lambda n:round(run.T0[run.NAME.index(n)+1]-run.T0[run.NAME.index(n)],2)
from b1 import wd,v
rel=lambda n,T:round(T-run.T0[run.NAME.index(n)],2)
b=rel('hut3a',wd(69,'so they')-.1);N['hut3a']=[dict(rule='touch',object='plank',on='hand',person='man',**{'from':0,'until':b-.05})]
a=rel('aboard3',wd(74,'and took')-.1);N['aboard3']=[dict(rule='touch',object='rung',on='hand',person='man',**{'from':.3,'until':a-.15}),dict(rule='support',object='crate',on='ice',person='man2',**{'from':a+2.75,'until':'end'})]
f=rel('five1',wd(98,'and people')-.1);N['five1']=[dict(rule='touch',object='coin',on='hand',person='man',**{'from':f+x,'until':f+y}) for x,y in((.1,1.0),(2.4,3.3))]
w=rel('two1',wd(99,'but they')-.1);N['two1']=[dict(rule='support',object='wagon',on='ground',person='man',**{'from':w+.1,'until':'end'})]
N['filming']=[dict(rule='touch',object='boom',on='hand',person='sound',**{'from':.1,'until':'end'})]
N['stop1']=[dict(rule='touch',object='boom',on='hand',person='sound',**{'from':.1,'until':'end'})]
N['soap6']=[dict(rule='into',object='stick',on='liquid',**{'from':0,'until':'end'})]
for n in('fam2','spring2'):N[n]=[dict(rule='seated',object='seated',on='floor',**{'from':0,'until':'end'})]
json.dump(N,open('scenes.json','w'),indent=1)
