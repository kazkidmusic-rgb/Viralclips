"""trick 1: a gym from the side, six players, two balls, one visitor. Players walk behind and in front of each other. The answer is COUNTED from the list below."""
from y import *
from man import Man
CT=20.;PD=.56;HALF=LC=190.
TY=dict(jac='FFCD40',jac2='E0A41F',tro='F4F6F8',band='E0A41F',nopack=1);TB=dict(jac='3A4A8C',jac2='2B3868',tro='23284A',band='2B3868',nopack=1)
# name: (team, ground, size, look, stations [(from second, to second, station)]); a station is half a step (stations x 95 x size pixels)
def L_(**k):return k
PL=dict(
 y0=(TY,885,1.12,L_(hair='2B1D2E',skin='B87A52',short=1),330,((1.6,3.6,2),(6.4,8.8,8),(11.4,13.8,1),(16.0,18.2,3))),
 y1=(TY,975,1.26,L_(hair='7A4A32',skin='F0BFA0'),1000,((2.1,4.1,6),(6.9,9.3,3),(11.9,14.3,6),(16.5,18.7,4))),
 y2=(TY,925,1.18,L_(hair='D9A24B',skin='F2C9A8',short=1),1560,((1.2,3.2,-4),(6.0,8.4,1),(11.0,13.4,-3),(15.6,17.8,-5))),
 b0=(TB,905,1.15,L_(hair='3A2A22',skin='E9B592',short=1),640,((1.8,3.8,-4),(6.6,9.0,-1),(11.6,14.0,-4),(16.2,18.4,-2))),
 b1=(TB,950,1.22,L_(hair='2B1D2E',skin='8A5636'),1290,((2.4,4.4,2),(7.2,9.6,-5),(12.2,14.6,1),(16.8,19.0,-1))),
 b2=(TB,1000,1.30,L_(hair='8A5636',skin='F0BFA0',short=1),220,((1.0,3.0,5),(5.8,8.2,0),(10.8,13.2,3),(15.4,17.6,5))))
def sched(t0,step,n,order):
    o=[];h=order[0]
    for i in range(n):a=t0+i*step;j=order[(i+1)%len(order)];o.append((round(a,2),h,j));h=j
    return o
PASS=dict(y=sched(.75,1.345,14,(0,1,2,1,0,2)),b=sched(1.2,1.62,11,(2,0,1,0,2,1)))
N_PASS=len(PASS['y']);assert N_PASS==14
def sta(q,t):
    n=0.
    for a,b,m in q:
        if t>=b:n=m
        elif t>a:u=(t-a)/(b-a);return n+(m-n)*u*u*(3-2*u)
        else:break
    return n
def wx(p,t):_,g,s,_,x,q=PL[p];return x+s*sta(q,t)*95
def hold_(p,t):
    """who has the ball of this team at time t: ('has',i) or ('air',i,j,u)"""
    L=PASS[p];h=L[0][1]
    for a,i,j in L:
        if t>=a+PD:h=j
        elif t>=a:return ('air',i,j,(t-a)/PD)
    return ('has',h)
def face(p,t):
    """which way somebody looks: at the partner around a pass, otherwise where they walk, otherwise at the ball"""
    k,i=p[0],int(p[1])
    for a,x,j in PASS[k]:
        if x==i and a-.5<=t<a+.35:return 1 if wx(k+str(j),a+PD)>wx(p,a) else -1
        if j==i and a-.35<=t<a+PD+.12:return 1 if wx(k+str(x),a)>wx(p,a+PD) else -1
    v=wx(p,t+.05)-wx(p,t-.05)
    if abs(v)>2.:return 1 if v>0 else -1
    q=hold_(k,t)[1];return 1 if wx(k+str(q),t)>=wx(p,t) else -1
def arms(p,t):
    k,i=p[0],int(p[1]);rest=np.array([34.,-34.]);car=np.array([58.,-58.]);out=np.array([92.,-88.]);a=rest+np.array([4*sin(t*3+i),6*sin(t*2.3+i*2)])
    q=hold_(k,t)
    if q[0]=='has' and q[1]==i:a=car
    for s,x,j in PASS[k]:
        if x==i and s-.30<=t<s+.45:
            u=t-s;a=lerp(car,np.array([44.,-70.]),sm((u+.30)/.18)) if u<-.12 else lerp(np.array([44.,-70.]),out,sm((u+.12)/.12)) if u<.12 else lerp(out,rest,sm((u-.12)/.33))
        if j==i and s-.05<=t<s+PD+.3:u=t-s;a=lerp(rest,out,sm((u+.05)/.35)) if u<PD else lerp(out,car,sm((u-PD)/.25))
    return tuple(a)
_G={}
def sims():
    if _G:return _G
    for p,(tm_,g,s,lk,x,q) in PL.items():
        for f in(1,-1):
            pose=lambda t,p=p:dict(arm=arms(p,max(0,t)),arm2=tuple(np.array(arms(p,max(0,t)))+(6,8)),lean=.07,smile=.5,blink=bl(t,1.7+int(p[1]),5.1+int(p[1]),9.3,13.+int(p[1]),17.4),gaze=(1,0));_G[p,f]=Man(x,(lambda t,q=q,f=f:f*sta(q,max(0,t))*95),flat(g),s,f,pose=pose,cols={**tm_,**lk},hatless=True,wind=(-14,60)).run(CT+.4)
    return _G
def turn(p,t):
    """-1..1: turns around in 5 pictures"""
    d=4/24;a=face(p,t);b=face(p,t-d)
    if a==b:return a,1.
    lo,hi=t-d,t
    for _ in range(12):
        m=(lo+hi)/2
        if face(p,m)==b:lo=m
        else:hi=m
    u=(t-hi)/d;z=2*u-1;return (a if z>=0 else b),max(.42,abs(z))
def body(c,p,t):
    f,z=turn(p,t);m=sims()[p,f];F=m.F[min(max(0,int(round(t*24))),len(m.F)-1)];x=m.wx(F['X']);sh(c,x,m.g(0)+4,80*m.s);c.save();c.translate(x,0);c.scale(z,1);c.translate(-x,0);man.draw(c,F,m);c.restore()
def handpos(p,t):
    f,z=turn(p,t);m=sims()[p,f];F=m.F[min(max(0,int(round(t*24))),len(m.F)-1)];h=F['hip']+F['R']@np.asarray(arms(p,t));x=m.wx(F['X']);return np.array([x+f*z*m.s*(h[0]+12),m.s*h[1]*1.])+np.array([0,0]),m
def ballpos(k,t):
    q=hold_(k,t)
    if q[0]=='has':return handpos(k+str(q[1]),t)[0]
    _,i,j,u=q;a=[s for s,x,y_ in PASS[k] if x==i and y_==j and s<=t<s+PD][0];A=handpos(k+str(i),a)[0];B=handpos(k+str(j),a+PD)[0];return lerp(A,B,u)+np.array([0,-120*sin(pi*u)])
def hallway(c):
    c.drawPaint(pt('E6D9C2'));rect(c,0,560,1920,150,'B9543E');rect(c,0,552,1920,12,'FFF4E2');rect(c,0,700,1920,12,'FFF4E2');[rect(c,i*240-6,0,12,552,'D6C6AA') for i in range(1,8)]
    for i in(1,2,5,6):rr(c,i*240+30,110,180,190,8,pt('BFE0EE'));rect(c,i*240+116,110,8,190,'FFFFFF');rect(c,i*240+30,200,180,8,'FFFFFF')
    rect(c,0,712,1920,370,'D9A066');[rect(c,0,712+int(26*i+4.4*i*i),1920,3,'C98E55') for i in range(8)];c.drawPath(ell(960,900,330,92),ln('FFF4E2',8));c.drawLine(960,712,960,808,ln('FFF4E2',8));c.drawLine(960,992,960,1080,ln('FFF4E2',8))
    rr(c,846,150,228,150,8,pt('FFFFFF'));rr(c,846,150,228,150,8,ln('8A94A8',8));rr(c,916,212,88,66,4,ln(RD,8));c.drawPath(ell(960,306,52,13),ln('F0702A',9));[c.drawLine(960+q*50,310,960+q*30,384,ln('FFFFFF',4)) for q in(-1,-.5,0,.5,1)];[c.drawLine(960-46+i*4,328+18*i,960+46-i*4,328+18*i,ln('FFFFFF',4)) for i in range(3)]
PS=(7.2,16.6)                                       # the visitor: walks in, stands in the middle, waves, walks out
def pengx(t):
    a,b=PS
    if t<10.4:return lerp(2080,985,(t-a)/(10.4-a)),1.
    if t<13.2:return 985.,0.
    return lerp(985,-160,(t-13.2)/(b-13.2)),1.
def penguin(c,x,y,s,t,walk_=1.,wave=0.,f=-1,joy=0.):
    """waddles; wave 0..1 lifts one flipper"""
    st=t*2*pi*1.5;r=7*sin(st)*walk_;hop=7*abs(sin(st))*walk_;B='232A4A';c.drawPath(ell(x,y+4,104*s,13*s),pt('4A3B66',.24));G(c,x,y-hop*s,s,r)
    for q in(-1,1):l=max(0,sin(st+(0 if q>0 else pi)))*walk_;c.drawPath(smooth([(q*42-34,-4-16*l),(q*42-10,-22-16*l),(q*42+16,-22-16*l),(q*42+36,-4-16*l),(q*42,4-16*l)],30),pt('F0912B'))
    fl=lambda q,a:(c.save(),c.translate(q*96,-262),c.rotate(a),fill(c,smooth([(-20,0),(q*2,-14),(20,0),(20,96),(4,164),(-14,150),(-24,90)],40),B,6,.2),c.restore())
    fl(1,-12-6*sin(st)*walk_);fill(c,smooth([(-108,-60),(-122,-180),(-92,-300),(-70,-380),(0,-428),(70,-380),(92,-300),(122,-180),(108,-60),(50,-14),(-50,-14)],110),B,14,.2);c.drawPath(smooth([(-80,-70),(-92,-180),(-62,-284),(0,-306),(62,-284),(92,-180),(80,-70),(34,-26),(-34,-26)],90),pt('FFFFFF'));k=f*16*walk_
    c.drawPath(smooth([(k-60,-340),(k-48,-388),(k-6,-370),(k,-362),(k+6,-370),(k+48,-388),(k+60,-340),(k+34,-300),(k,-290),(k-34,-300)],60),pt('FFFFFF'));e=bl(t,8.6,10.8,12.6,14.4)
    for q in(-1,1):c.drawPath(ell(k+q*28,-350,9,12*(1-.9*e)+.6),pt('17152E'));c.drawCircle(k+q*28+3,-354,3 if e<.5 else 0,pt('FFFFFF'));c.drawPath(ell(k+q*46,-326,10,6),pt('F6A9B0',.8))
    c.drawPath(smooth([(k-18+f*4*walk_,-334),(k,-342),(k+18+f*4*walk_,-334),(k+f*16*walk_,-312)],30),pt('F0912B'));a=12+6*sin(st)*walk_;fl(-1,lerp(a,150+22*sin(t*9),wave));c.restore()
def play(c,t,odd=True,ring_=0.,calm=0.):
    t=min(max(0,t),CT);hallway(c);o=sorted(PL,key=lambda p:PL[p][1]);bs={k:ballpos(k,t) for k in 'by'};own={}
    for k in 'by':
        q=hold_(k,t);own[k]=k+str(q[1]) if q[0]=='has' else (k+str(q[1]) if q[3]<.5 else k+str(q[2]))
    done=False
    def vis_():
        if odd and PS[0]<t<PS[1]:
            x,w=pengx(t);wv=sm((t-10.8)/.3)*(1-sm((t-12.8)/.3));penguin(c,x,962,.92,t,w if w else 0.,wv);ring_>0 and c.drawPath(ell(x,772,190,250),ln('FF5B4D',13,ring_))
    for p in o:
        if not done and PL[p][1]>960:vis_();done=True
        body(c,p,t)
        for k in 'b':
            if own[k]==p:x,y=map(float,bs[k]);h='FFFFFF' if k=='y' else 'E8682A';c.drawCircle(x,y,33,pt(h));c.drawCircle(x,y,33,ln(NV,5));a=t*3;c.drawPath(skia.Path().addArc(skia.Rect.MakeLTRB(x-22,y-33,x+22,y+33),0,360),ln(NV,3,.5)) if k=='b' else c.drawCircle(x,y,11,pt('C9D2DA'))
    x,y=map(float,bs['y']);c.drawCircle(x,y,34,pt('FFFFFF'));c.drawCircle(x,y,34,ln(NV,5));c.drawCircle(x,y,11,pt('C9D2DA'))          # the counted ball is always in front
