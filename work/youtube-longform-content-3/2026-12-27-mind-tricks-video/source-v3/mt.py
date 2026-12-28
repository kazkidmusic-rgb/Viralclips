"""moments of the finished video that are measured (video picture numbers) -> mt.json"""
import json,math,run
from base import v,ve,wd
import b1,b2,b3,y,gym
F=lambda T:78+math.ceil(T*24-1e-6);hexa=lambda h:[int(h[i:i+2],16) for i in(0,2,4)];sc=dict(zip(run.NAME,run.T0));en={n:run.T0[i+1] for i,n in enumerate(run.NAME)}
A=y.mid8(*y.A8);B=y.mid8(*y.B8);late=[78+b1.N0+n for n in range(int((ve(52)-(v(49)-.2))*24)) if n%y.P7==y.K7]
json.dump(dict(circles=[dict(name=n,frame=F(T),x=x,y=560,r=y.RM) for n,T,x in(('during the question',ve(32)+3,(b1.XL,b1.XR)),('other circles gone',b1.MV[1]-.1,(b1.XL,b1.XR)),('circles back',ve(35)+2,(b1.XL,b1.XR)))],together=dict(frame=F(b1.MV[2]+.3),x=960,y=560,r=y.RM),
 grays=[dict(name=n,frame=F(T),a=A,b=B,mid=[(A[0]+B[0])/2,(A[1]+B[1])/2] if k else None) for n,T,k in(('during the question',ve(41)+3,0),('with the bridge',v(43)+.5,1),('bridge gone',ve(45)+3,0))],gray=hexa(y.GY),
 rows=dict(squares=F(ve(16)+4),words=F(ve(21)+4),x=[y.RX(i) for i in range(12)],y=[y.RY(i) for i in range(12)],ink=[hexa(i[1]) for i in y.INK],want=y.ROW),
 marks=dict(frames=late,deg=y.DG,k0=[n-78-b1.N0 for n in late],stop=[78+b1.N0+b1.SF,78+b1.N0+b1.SF+30],cx=y.C7[0],cy=y.C7[1]),
 empty=dict(a=F(b2.OUT6)+2,b=F(v(69)-.2)-2),town=dict(a=F(b2.SW)+2,b=F(v(98)-.2)-2),spots=dict(a=F(sc['twelve'])+14,b=F(v(117))-3),
 room=dict(a=F(v(101)-.2)+16,b=F(v(105)-.1)-1,lamp=[y.LX-110,320,220,650]),
 passes=dict(a=F(b3.C1),one=F(b3.C1),two=F(b3.R1),rs=b3.RS,n=int((20-b3.RS-.6)*24),list=gym.PASS['y'],pd=gym.PD,said=14),
 waits=dict(squares=(F(ve(16)),F(v(17))),words=(F(ve(21)),F(v(22))),circles=(F(ve(32)),F(b1.MV[0])),grays=(F(ve(41)),F(b1.BR)),flash=(F(ve(52)),F(v(53))),balloon=(F(ve(63)),F(b2.OUT6)),dot=(F(ve(79)),F(v(80))),spiral=(F(v(88)),F(b2.SW)),room=(F(ve(103)),F(v(105))),spots=(F(ve(114)),F(v(116))),count=(F(ve(130)),F(b3.wd(131,'fourteen')))),
 scenes={n:(F(sc[n]),F(en[n])) for n in run.NAME if n not in run.CARDS}),open('mt.json','w'),indent=1)
