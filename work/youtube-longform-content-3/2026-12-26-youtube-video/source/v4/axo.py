from lib import *
X=dict(b='FF9DB5',b2='FFC4D2',gill='E5446D',fin='FFD3DF',eye='241532',bl='FF7D9C')
GR=[(-6,-66,-1.95),(-16,-50,-2.42),(-20,-32,-2.95)]      # gill roots on the head, direction
class Axo:
    """walks on the lake bed; planted feet do not slide. facing right. scale 1: about 420 px long"""
    def __init__(s,x0,ground,speed=70,sc=1.,warm=2.,ph=0,swim=None):
        s.g,s.v,s.s,s.x0=ground,speed,sc,x0;s.t=-warm;s.T=1.3;s.F=[];s.sw=swim;r,d=s.roots();s.ch=Chains(r,d,np.array([62,70,66,54,60,56])*sc,9,30,9,.45);s.ph=np.arange(6)*.9
    def pose(s,t):
        x=s.x0+s.v*t;y=s.g(x)-52*s.s+2.5*s.s*sin(2*pi*t/s.T*2);return np.array([x,y]),(s.g(x+80)-s.g(x-80))/160*.8+.02*sin(2*pi*t/s.T)
    def roots(s):
        p,a=s.pose(s.t);R=rot(a);hd=np.array([128,-14.]);r=[];d=[]
        for k in(0,1):
            for x,y,q in GR:r.append(hd+np.array([x+(14 if k else 0),y*.62+(4 if k else 8)]));d.append([cos(q-(.28 if k else 0)),sin(q-(.28 if k else 0))])
        return p+(R@np.array(r).T).T*s.s,(R@np.array(d).T).T
    def step(s,dt):
        r,d=s.roots();u=np.linspace(0,1,9);s.ch.step(r,d,(.9*np.sin(2*pi*(.5*s.t-.5*u[None])+s.ph[:,None])*u[None]+.5*u[None])/(60*s.s),dt,np.array([5*sin(s.t*.9),-4.]));s.t+=dt
    def foot(s,off,ph,t,body):
        """where a foot is: planted while the body passes over it, then lifted forward"""
        st=s.v*s.T*.62;q=(t/s.T+ph)%1;n=math.floor(t/s.T+ph);xc=lambda k:s.x0+s.v*(k-ph+.31)*s.T+off*s.s
        if q<.62:x=xc(n);h=0;r=0
        elif s.v==0:x=xc(n);h=0;r=0
        else:u=(q-.62)/.38;x=lerp(xc(n),xc(n+1),sm(u));h=24*sin(pi*u)*s.s;r=sin(pi*u)
        return np.array([x,s.g(x)-h]),r
    def run(s,dur):
        while s.t<-1e-9:s.step(DT)
        for i in range(int(round(dur*FPS))+1):
            p,a=s.pose(s.t);s.F.append(dict(t=s.t,p=p,a=a,g=s.ch.p.copy(),ft=[s.foot(o,q,s.t,p) for o,q in((104,0),(-62,.5),(86,.5),(-84,0))]))
            for _ in range(SUB):s.step(DT)
        return s
def gill(c,p,sc,h,L):
    n=26;P=spline(p,n);T=nz(np.gradient(P,axis=0));N=np.stack([-T[:,1],T[:,0]],1)
    for i in range(3,n,2):
        l=(20*sin(pi*min(1,(i-1)/n*1.05))**.7+4)*sc
        for sg in(-1,1):d=nz(N[i]*sg+T[i]*.75);c.drawPath(tube([P[i],P[i]+d*l*.6,P[i]+d*l+T[i]*l*.2],[2.3*sc,1.9*sc,.8*sc]),pt(h))
    fill(c,tube(P,np.linspace(7.5,2.2,n)*sc),h,3*sc,.22,light=L)
def limb(c,hip,ft,lift,sc,h,L,toes=4,front=True):
    l1,l2=34*sc,36*sc;d=ft-hip;D=min(np.linalg.norm(d),(l1+l2)*.995);a=math.atan2(d[1],d[0]);q=math.acos(max(-1,min(1,(l1*l1+D*D-l2*l2)/(2*l1*D))));k=hip+l1*np.array([cos(a+(q if front else -q)),sin(a+(q if front else -q))])
    for j in range(toes):
        b=lerp(-.05,1.05,j/(toes-1))+lift*.7;c.drawPath(tube([ft,ft+np.array([cos(b)*.95,sin(b)*.32+.02+lift*.4])*(24 if j not in(0,toes-1) else 19)*sc],[5.4*sc,3.6*sc]),pt(dk(h,.10)))
    fill(c,tube([hip,(hip+k)/2,k,(k+ft)/2,ft],np.array([19,15.5,12.5,10.5,9])*sc,24),h,5*sc,.2,light=L)
def face(c,L,t,blink=0,look=(0,0),sc=1):
    """head in its own frame, snout to +x"""
    hd=smooth([(-34,-34),(-6,-50),(30,-49),(60,-33),(74,-8),(66,12),(38,24),(0,27),(-34,22)],100)
    def inn(c):
        c.drawPath(smooth([(80,2),(60,8),(20,10),(-20,6),(-44,40),(40,44),(90,30)],50),pt(X['b2']));c.drawPath(ell(26,-2,11,6.5),pt(X['bl'],.55))
        for x,y,r in((-8,-38,3),(8,-43,2.2),(24,-40,2.8),(-18,-24,2.4)):c.drawCircle(x,y,r,pt(X['bl'],.7))
    fill(c,hd,X['b'],8,.18,light=L,extra=inn);c.drawPath(poly(spline([(73,-3),(60,6),(42,8),(26,5),(17,-1)],20),False),ln('B23A62',3.6));c.drawPath(ell(66,-15,2.2,1.6),pt('B23A62'))
    if blink<.6:c.drawPath(ell(40,-22,8.5,9.5*(1-blink)),pt(X['eye']));c.drawCircle(43+look[0]*2,-26,3,pt('FFFFFF'));c.drawCircle(37.5,-18.5,1.4,pt('FFFFFF',.8))
    else:c.drawPath(poly(spline([(31,-22),(40,-18),(49,-22)],8),False),ln(X['eye'],3))
def draw(c,f,s,blink=0,skip=None,armfn=None,look=(0,0),far=True):
    sc=s.s;FA=far;p,a=f['p'],f['a'];R=rot(a);t=f['t'];w=lambda x,y:p+R@np.array([x,y],float)*sc;m=skia.Matrix.MakeAll(R[0,0]*sc,R[0,1]*sc,p[0],R[1,0]*sc,R[1,1]*sc,p[1],0,0,1);L=nz(R.T@LIGHT)
    far=dk(X['b'],.22)
    for k in(3,4,5):gill(c,f['g'][k],sc,dk(X['gill'],.28),LIGHT)
    if FA:limb(c,w(92,4),f['ft'][2][0],f['ft'][2][1],sc,far,LIGHT,4,False);limb(c,w(-66,6),f['ft'][3][0],f['ft'][3][1],sc,far,LIGHT,5,True)
    c.save();c.concat(m);u=np.linspace(0,1,40);X_=lerp(110,-300,u);wv=(u**1.5)*26*np.sin(2*pi*(t/1.3-u*1.05));Y=-4+wv+6*u;sp=np.stack([X_,Y],1);r=np.interp(u,[0,.12,.3,.46,.6,.8,1],[27,33,35,29,19,10,2.5])
    fr=np.interp(u,[0,.10,.3,.55,.75,.92,1],[0,8,22,36,42,30,6]);N=np.stack([-nz(np.gradient(sp,axis=0))[:,1],nz(np.gradient(sp,axis=0))[:,0]],1);N*=np.sign(N[:,1:2]);up=sp-N*(r+fr*.62)[:,None];lo=sp+N*(r+np.interp(u,[0,.5,.62,.85,1],[0,0,14,18,4]))[:,None]
    c.drawPath(poly(np.concatenate([up,lo[::-1]])),pt(X['fin'],.88))
    for i in range(10,38,3):c.drawPath(poly([sp[i]-N[i]*r[i]*.8,sp[i]-N[i]*(r[i]+fr[i]*.5)+np.array([-7,0])],False),ln(X['b'],2.2,.8))
    def inn(c):
        c.drawPath(tube(sp+N*(r*.75)[:,None],r*.5),pt(X['b2']))
        for i,k in((8,-.5),(12,-.2),(15,-.62),(19,-.3),(22,-.6),(27,-.2)):c.drawCircle(float(sp[i,0]+N[i,0]*r[i]*k),float(sp[i,1]+N[i,1]*r[i]*k),3.6,pt(X['bl'],.6))
    fill(c,tube(sp,r),X['b'],8,.18,light=L,extra=inn);c.restore()
    limb(c,w(-46,8),f['ft'][1][0],f['ft'][1][1],sc,X['b'],LIGHT,5,True)
    if armfn:armfn(c,w,sc)
    else:limb(c,w(102,6),f['ft'][0][0],f['ft'][0][1],sc,X['b'],LIGHT,4,False)
    c.save();c.concat(m);c.translate(128,-14);face(c,L,t,blink,look);c.restore()
    for k in(0,1,2):gill(c,f['g'][k],sc,X['gill'],LIGHT)
