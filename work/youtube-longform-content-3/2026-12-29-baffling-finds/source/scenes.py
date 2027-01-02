import json,run
L='Claude looked at two or more stills of this scene at different moments';N={n:dict(none='no measured support or grip in this scene; checked by eye only',looked=L) for n in run.NAME}
from b1 import wd,v
rel=lambda n,T:round(T-run.T0[run.NAME.index(n)],2)
S=lambda o,on,p,a=.1,b='end',**k:dict(rule='support',object=o,on=on,person=p,**{'from':a,'until':b},**k)
N['wait0']=[S('tank','tab','tank',overlap='the foot of the tank stands a few pixels in the thick table top')]
N['gold0']=[S('orb','rock','orb',.1,rel('gold0',wd(1,'and nobody')-.1)-.1,overlap='the thing is stuck to the rock, its foot lies in the uneven stone')]
N['pick1']=[dict(rule='touch',object='grip',on='orb',person='orb',**{'from':1.05,'until':rel('pick1',wd(87,'it only')-.1)-.1})]
N['value4']=[S('tray','tab','tray',overlap='the tray lies flat on the table top')]
N['night4']=[S('can','ground','can',overlap='the can stands a little into the loose earth')]
json.dump(N,open('scenes.json','w'),indent=1)
