"""which moments of the finished video have to be measured (video frame numbers) -> mt.json"""
import json,math,run
from base import v,ve,wd
import b1,b2,b3,w
F=lambda T:78+math.ceil(T*24-1e-6);L=run.LEN if hasattr(run,'LEN') else None;T0=dict(zip(run.NAME,run.T0))
hexa=lambda h:[int(h[i:i+2],16) for i in(0,2,4)]
fl=[]
for s in('marker','mark2'):pass
json.dump(dict(
 circles=[dict(name=n,frame=F(T),x=x,y=560,r=w.RM) for n,T,x in(('during the question',ve(23)+2.,(520,1390)),('answer shown',wd(27,'put a ruler')-.5,(960-w.RM-12,960+w.RM+12)),('with the ruler',ve(34)-.3,(520,1390)))],
 grays=[dict(name=n,frame=F(T),x=x,y=560) for n,T,x in(('during the question',ve(37)+2.,b1.PX),('surroundings covered',wd(39,'identical')+1.,b1.PX),('moved together',wd(40,'directly')+1.,(830,1090)),('surroundings back',v(42)+1.,b1.PX))],
 rows=dict(shapes=F(ve(76)+3.),words=F(ve(77)+3.),x=[w.RX(i) for i in range(8)],y=[w.RY(i) for i in range(8)],ink=[hexa(i[1]) for i in w.INK],want=w.ROW),
 flash=dict(a=F(v(47)-.2),b=F(ve(48)+5.),x=w.FLX,y=560,marker=hexa(w.CY)),
 replay=dict(one=F(w_ if 0 else b3.C0),two=F(b3.R0),n=int(3.2*24)),court=dict(one=F(b3.N0),two=F(b3.R1),n=int(14.5*24)),
 waits=dict(circles=[F(ve(23)),F(b1.MV[0]),F(wd(26,'same')-.1)],grays=[F(ve(37)),F(b1.CV[0]),F(wd(39,'identical')-.1)],flash=[F(ve(48)),F(wd(49,'even when'))],syllable=[F(b2.BA2[-1]+.3),F(wd(73,'makes'))],change=[F(ve(101)),F(v(103))],passes=[F(b3.N0+b3.CT),F(b3.ANS)]),
 rowtime=[F(ve(76)),F(ve(77)),b3.RT]),open('mt.json','w'),indent=1)
