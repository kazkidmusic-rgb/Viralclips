from lib import *
A=dict(o='FF5B4D',spot='FF8468',und='FFC2A1',cup='F59A7E',eye='FFC53D',pup='1A1633')
class Octo:
    """jet-swimming octopus. scale 1: mantle about 230 px long"""
    def __init__(s,pos,ang,sc=1.,period=1.7,power=1500,phase=0,warm=3.,turn=None,seed=2):
        s.s=sc;s.P=period;s.pw=power*sc;s.t0=phase;s.turn=turn;s.pos=np.zeros(2);s.vel=np.zeros(2);s.ang=ang;s.g=np.random.default_rng(seed);s.ph=s.g.uniform(0,6,8);s.x=np.array([-1,-.72,-.42,-.12,.18,.46,.74,1.]);s.fan=s.x*.75
        s.cs=np.array([-1,1,-1,-1,1,1,-1,1.]);r,d=s.roots(0,.6);s.ar=Chains(r,d,sc*s.g.uniform(330,400,8),24,13,1.6,.30);s.t=-warm;s.c=0;s.F=[]
        s.warm=warm;s.start=np.array(pos,float)
    def ax(s):return np.array([sin(s.ang),-cos(s.ang)])                       # from arms to top of the mantle
    def roots(s,c,sp):
        a=s.ax();r=np.array([-a[1],a[0]]);b=s.pos-a*62*s.s;x=s.x;rt=b+(x*58*(1-.18*c)*s.s)[:,None]*r-((1-x*x)*20*s.s)[:,None]*a;an=x*(sp);d=-a[None]*np.cos(an)[:,None]+r[None]*np.sin(an)[:,None];return rt,d
    def step(s,dt):
        t=s.t;x=((t-s.t0)/s.P)%1;c=sm(x/.16)*(1-sm((x-.2)/.6));dc=max(0,(sm((x+.002)/.16)-sm(x/.16))/.002)/s.P if x<.16 else 0;s.c=c
        if s.turn:s.ang=s.turn(t)
        s.vel=s.vel+dt*(s.ax()*dc*s.pw*.55-s.vel*(1.0+.0012*np.linalg.norm(s.vel)/s.s)+np.array([0,14*s.s]));s.pos=s.pos+dt*s.vel
        sp=.30+.95*sm((x-.25)/.5)*(1-sm((x-.93)/.07));r,d=s.roots(c,sp);u=np.linspace(0,1,24);L=s.ar.l[0]*23
        cv=(s.cs[:,None]*(5.2*u[None]**2*(1-.6*c)*(1+.3*np.sin(s.ph)[:,None]))+2.6*np.sin(2*pi*(.40*t-.85*u[None])+s.ph[:,None])*u[None]*(1-.4*c))/L
        s.ar.step(r,d,cv,dt,np.array([5*sin(t*.8),4*sin(t*1.1)])*s.s);s.t+=dt
    def run(s,dur):
        while s.t<-1e-9:s.step(DT)
        off=s.start-s.pos;s.pos=s.pos+off;s.ar.p=s.ar.p+off
        for i in range(int(round(dur*FPS))+1):
            s.F.append(dict(pos=s.pos.copy(),ang=s.ang,c=s.c,t=s.t,arms=s.ar.p.copy(),v=s.vel.copy()))
            for _ in range(SUB):s.step(DT)
        return s
def arm(c,p,sc,cs,back,g):
    u=np.linspace(0,1,24);r=(25*(1-u)**.85+3.2+13*np.exp(-u*9))*sc;n=46;P=spline(p,n);R=np.interp(np.linspace(0,1,n),u,r);T=nz(np.gradient(P,axis=0));N=np.stack([-T[:,1],T[:,0]],1)*(cs)
    base=dk(A['o'],.20) if back else A['o'];un=dk(A['und'],.20) if back else A['und'];path=tube(P,R)
    def inn(c):
        w=np.clip(np.linspace(-.35,1,n)*1.6,0,1);c.drawPath(tube(P+N*(R*(1.25-.52*w))[:,None],R*.70),pt(un))
        s=1.2
        while s<n-3:
            i=int(s);f=s-i;q=(P[i]*(1-f)+P[i+1]*f)+N[i]*R[i]*(1.12-.42*w[i]);rr=R[i]*.27
            if rr>1:c.drawCircle(float(q[0]),float(q[1]),float(rr),pt(dk(A['cup'],.15) if back else A['cup']));c.drawCircle(float(q[0]),float(q[1]),float(rr*.45),pt(dk(A['cup'],.35)))
            s+=max(.8,R[i]*.62/np.linalg.norm(P[1]-P[0]))
    fill(c,path,base,5*sc,.16,extra=inn)
SPOT=[(-46,-150,17,11),(-20,-196,11,15),(26,-176,20,13),(52,-128,12,17),(-62,-104,10,13),(4,-128,14,10),(34,-216,9,8),(-34,-240,9,7),(-8,-92,8,7),(66,-168,8,10),(-70,-166,7,9),(12,-250,7,6)]
def draw(c,f,sc,look=(1,0),blink=0,xray=None,side=1,eyes=True):
    """side: which way the face is turned (+1 right)"""
    ang,co,pos=f['ang'],f['c'],f['pos'];order=[1,6,3,4,0,7,2,5];cs=[-1,1,-1,-1,1,1,-1,1]
    for k,j in enumerate(order):arm(c,f['arms'][j],sc,cs[j],k<4,None)
    c.save();c.translate(float(pos[0]),float(pos[1]));c.rotate(math.degrees(ang));c.scale(sc,sc)
    w=1-.17*co;l=1+.06*co;sw=7*sin(f['t']*3.7-1)                             # mantle squeezes with every jet
    o=skia.Path();q=np.array([(-60,58),(-66,10),(-50,-36),(-78*w,-92),(-92*w,-160*l),(-62*w+sw,-236*l),(0+sw*1.6,-268*l),(62*w+sw,-236*l),(92*w,-160*l),(78*w,-92),(50,-36),(66,10),(60,58),(30,80),(0,86),(-30,80)],float);body=smooth(q,130)
    L=rot(-ang)@LIGHT
    def inn(c):
        for x,y,a,b in SPOT:c.drawPath(ell(x*w+sw*max(0,-y-90)/170,y*l,a,b,x*.02),pt(A['spot']))
        for x,y,a in((-30,30,6),(20,44,7),(-8,62,5),(38,16,5)):c.drawPath(ell(x,y,a,a*.8),pt(A['spot']))
        if xray:xray(c)
    fill(c,body,A['o'],15,.20,light=L,extra=inn)
    # siphon: the hose that makes the jet
    c.save();c.translate(-54*side,34);c.rotate(38*side);fill(c,tube(np.array([[0,-8],[0,14],[0,34]]),[17,13,10+4*co],8),A['o'],5,.2,light=L);c.drawPath(ell(0,37,8+3*co,4),pt('8E2440'));c.restore()
    if eyes:
        for x,near in((-40+16*side,side<0),(40+16*side,side>0)):
            r=27 if near else 24;y=-16;c.save();c.translate(x,y);fill(c,ell(0,0,r+8,r+7),A['o'],5,.2,light=L);c.rotate(-math.degrees(ang)*.75)    # pupils stay level, like the real animal
            c.save();c.clipPath(ell(0,0,r,r*.94),skia.ClipOp.kIntersect,True);c.drawPaint(pt('FFF4DC'));lx,ly=look[0]*7,look[1]*6;c.drawCircle(lx,ly,r*.76,pt(A['eye']));c.drawCircle(lx,ly,r*.76,ln('E08A1E',3));c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(lx-r*.50,ly-r*.21,r,r*.42),r*.2,r*.2),pt(A['pup']));c.drawCircle(lx+r*.3,ly-r*.34,r*.13,pt('FFFFFF'))
            lid=-r*.42+blink*r*1.5;c.drawRect(skia.Rect.MakeLTRB(-r*1.3,-r*1.4,r*1.3,lid),pt(dk(A['o'],.10)));c.drawLine(-r*1.2,lid,r*1.2,lid,ln(dk(A['o'],.42),3.2));c.restore();c.restore()
    c.restore();return body
