import json,run
L='Claude looked at two or more stills of this scene at different moments';N={n:dict(none='no measured support or grip in this scene; checked by eye only',looked=L) for n in run.NAME}
from b1 import wd,v
D=lambda n:round(run.T0[run.NAME.index(n)+1]-run.T0[run.NAME.index(n)],2)
rel=lambda n,T:round(T-run.T0[run.NAME.index(n)],2)
S=lambda o,on,p,a=.1,b='end',**k:dict(rule='support',object=o,on=on,person=p,**{'from':a,'until':b},**k)
for n in('wound7','pick7','juice7','cover7','five7'):N[n]=[dict(rule='touch',object='orang',on='bough',person='orang',**{'from':.1,'until':'end'})]
for n in('expect1','still1'):N[n]=[S('rac','sill','rac',overlap='it sits on the ledge, its paws and tail hang a few pixels over the front edge')]
N['box10']=[S('crate','ground','crate',rel('box10',wd(10,'that opened')-.1)+.05,overlap='the lids lie on the grass, a few pixels in it')]
N['plank1']=[dict(rule='touch',object='plank',on=o,person='man',**{'from':2.8,'until':'end'}) for o in('sill','street')]+[dict(rule='touch',object='man',on='plank',person='man',**{'from':.1,'until':3.9})]
a,b=rel('down8',wd(33,'went down')),rel('down8',wd(33,'and dived')-.1);N['down8']=[dict(rule='touch',object='peng',on='chute',person='peng',**{'from':round(a+.05,2),'until':round(b-.05,2)})]
N['table3']=[S('harn','tab','harn',overlap='the clip lies flat on the table top')]
json.dump(N,open('scenes.json','w'),indent=1)
