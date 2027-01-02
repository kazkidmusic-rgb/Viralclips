from lib import *
D=dict(suit='FFC93B',trim='23336B',tank='F2F5FA',hair='5B2A86',skin='E9A57C',glass='8FE3F2',dark='1A1B3A',red='FF5B4D')
class Diver:
    """side view, swims along +x of its own frame (body angle ang, 0 = level, facing right). flip=-1 faces left. Tank, straps and head sit rigidly in the body frame."""
    def __init__(s,path,ang,sc=1.,kick=1.05,reach=.6,amp=1.,look=0,warm=3.,flip=1):
        s.path,s.angf,s.s,s.w,s.reach,s.amp,s.look,s.warm,s.flip=path,ang,sc,2*pi*kick,reach,amp,look,warm,flip;s.F=[];s.t=-warm;g=np.random.default_rng(5);s.n=9;s.L=sc*g.uniform(120,185,s.n);s.ph=g.uniform(0,.9,s.n);s.off=np.linspace(-1,1,s.n);p,M=s.fr(s.t);r,d=s.roots(p,M);s.h=Chains(r,d,s.L,15,5.5,.8,.38)
        g=np.array([[0,0]]);s.hose=None
    def fr(s,t):
        a=s.angf(t);p=np.array(s.path(t),float)+np.array([0,5*s.s*sin(2*s.w*t+.6)]);return p,rot(a)@np.diag([s.s*s.flip,s.s]) if s.flip>0 else rot(a)@np.diag([-s.s,s.s])
    def head(s,t):
        l=s.look(t) if callable(s.look) else s.look;return np.array([88,-22.]),-.10+l        # neck joint, head pitch in the body frame
    def mouth(s,t):
        p,M=s.fr(t);nk,ha=s.head(t);return p+M@(nk+rot(ha)@np.array([54,4.]))
    def roots(s,p,M):
        nk,ha=s.head(s.t);R=rot(ha);r=nk+(R@np.stack([-27-abs(s.off)*2,-62+s.off*7],0)).T;d=(R@np.stack([-np.ones(s.n),-.42+s.off*.30],0)).T;return p+(M@r.T).T,(M@d.T).T
    def step(s,dt):
        p,M=s.fr(s.t);r,d=s.roots(p,M);u=np.linspace(0,1,15);s.h.step(r,d,(.5*np.sin(2*pi*(.55*s.t-.7*u[None])+s.ph[:,None])*u[None])/s.L[:,None]*2.2,dt,np.array([4*sin(s.t*.7),3*sin(s.t*.9)-9*s.s]));s.t+=dt
    def run(s,dur):
        while s.t<-1e-9:s.step(DT)
        for i in range(int(round(dur*FPS))+1):
            p,M=s.fr(s.t);s.F.append(dict(p=p,M=M,t=s.t,hair=s.h.p.copy()))
            for _ in range(SUB):s.step(DT)
        return s
def leg(hip,w,t,ph,amp):
    """flutter kick from the hip; the knee only bends backwards, the fin lags behind and flexes"""
    a=.27*amp*sin(w*t+ph);kn=.10+.34*amp*max(0,sin(w*t+ph-1.0)+.25);an=.30*amp*sin(w*t+ph-1.9)
    dr=lambda q:np.array([-cos(q),sin(q)]);k=hip+dr(a)*92;f=k+dr(a-kn)*88;b=a-kn+an*.5;ft=f+dr(b)*26;n=np.array([-dr(b)[1],dr(b)[0]]);u=np.linspace(0,1,9);bend=-.55*amp*cos(w*t+ph-1.5);tip=ft+dr(b)[None]*(u*92)[:,None]+n[None]*(bend*46*u**2)[:,None];return k,f,ft,tip
def armpts(sh,a1,a2,l1=66,l2=60):
    e=sh+np.array([cos(a1),sin(a1)])*l1;return e,e+np.array([cos(a2),sin(a2)])*l2
def draw(c,f,d,mask_reflect=None,blink=0,gaze=(1,0),bub=None,lamp=False):
    t=f['t'];s=d.s;p,M=f['p'],f['M'];m=skia.Matrix.MakeAll(M[0,0],M[0,1],p[0],M[1,0],M[1,1],p[1],0,0,1);iM=np.linalg.inv(M);L=nz(iM@LIGHT);S=D['suit'];B=lambda h:dk(h,.24)
    hair=[(iM@(q-p).T).T for q in f['hair']]
    c.save();c.concat(m)
    def lg(hip,ph,far):
        k,an,ft,tip=leg(hip,d.w,t,ph,d.amp);K=B if far else (lambda h:h);n=len(tip);wd=np.interp(np.linspace(0,1,n),[0,.25,.8,1],[10,15,22,18])
        fill(c,tube(np.concatenate([[ft],tip]),np.concatenate([[9],wd]),26),K(D['trim']),5,.35,light=L)
        for q in(-.45,0,.45):
            N=np.stack([-nz(np.gradient(tip,axis=0))[:,1],nz(np.gradient(tip,axis=0))[:,0]],1);c.drawPath(poly((tip+N*(wd*q)[:,None])[1:],False),ln(lt(K(D['trim']),.16),2.4))
        fill(c,tube([hip,(hip+k)/2,k,(k+an)/2,an],[27,25,19,17.5,11.5],30),K(S),7,.22,light=L);fill(c,tube([an,an*.5+ft*.5,ft],[12,12.5,10],10),K(D['trim']),4,.35,light=L)
    def ar(sh,a1,a2,far):
        K=B if far else (lambda h:h);e,h=armpts(sh,a1,a2);v=nz(h-e);fill(c,tube([sh,(sh+e)/2,e,(e+h)/2,h],[17.5,16,13.5,12.5,10],26),K(S),6,.22,light=L);fill(c,tube([h-v*8,h+v*6],[11.5,11.5],6),K(D['trim']),3,.3,light=L)
        n=np.array([-v[1],v[0]]);fill(c,tube([h+v*6,h+v*15,h+v*27],[9.5,10,6],10),K(D['skin']),3,.2,light=L);c.drawPath(tube([h+v*9-n*5,h+v*19-n*10],[4.2,3.2]),pt(K(D['skin'])));return h+v*20
    sw=.07*sin(t*1.7);ar(np.array([62,8.]),.55+sw,.15+sw*1.4,True) if d.reach>0 else ar(np.array([62,8.]),2.5+sw,2.8,True)
    lg(np.array([-70,2.]),pi,True)
    # tank: one rigid piece on the back
    c.drawPath(tube([[70,-52],[92,-50],[104,-32],[112,-8]],4.5,24),pt(D['dark']))
    fill(c,tube([[64,-56],[77,-56]],[9,7],6),'B9C3D6',3,.3,light=L);tk=skia.Path();tk.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-58,-80,126,48),20,20));fill(c,tk,D['tank'],9,.20,light=L,extra=lambda c:c.drawRect(skia.Rect.MakeXYWH(-34,-82,16,52),pt(D['red'])))
    lg(np.array([-68,4.]),0,False)
    # torso: neck, ribs, waist, hip
    tor=smooth([(92,-20),(70,-33),(30,-35),(-20,-25),(-62,-26),(-92,-16),(-94,12),(-66,29),(-26,21),(16,30),(52,30),(80,14),(98,0)],110)
    def inn(c):
        c.drawPath(smooth([(100,-40),(60,-42),(52,-10),(64,40),(110,30)],40),pt(D['trim']));c.drawPath(poly([(-100,22),(-60,33),(-24,25),(20,34)],False),ln(D['trim'],9))
    c.drawPath(tube([[74,-12],[98,-24]],[17,14],8),pt(B(D['skin'])));fill(c,tor,S,10,.22,light=L,extra=inn)
    for x in(-26,38):c.drawPath(poly(spline([(x-3,-83),(x+3,-40),(x+5,0),(x,31)],16),False),ln(D['dark'],7.5))
    c.drawPath(poly([(38,6),(-24,8)],False),ln(D['dark'],6));c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-32,-1,16,17),4,4),pt('B9C3D6'))
    # hair behind the head, then head
    nk,ha=d.head(t);R=rot(ha)
    def strands(idx,h):
        for j in idx:fill(c,tube(hair[j],np.interp(np.linspace(0,1,15),[0,.12,.5,1],[7,11,10.5,1.2]),34),h,4,.28,light=L)
    strands((0,8,2,6),dk(D['hair'],.25));strands((1,7,3,5,4),D['hair'])
    c.drawPath(poly(spline(hair[4],30)[3:24],False),ln(lt(D['hair'],.25),3));c.drawPath(poly(spline(hair[3],30)[2:20],False),ln(lt(D['hair'],.16),2.4))
    c.save();c.concat(skia.Matrix.MakeAll(R[0,0],R[0,1],nk[0],R[1,0],R[1,1],nk[1],0,0,1));L=nz(rot(-ha)@L);head(c,L,t,mask_reflect,blink,gaze);c.restore()
    hd=ar(np.array([56,2.]),(.16 if d.reach>0 else 2.75)+sw*.6+(1-d.reach)*.5*(d.reach>0),(-.20 if d.reach>0 else 2.95)+sw,False);c.restore();return p+M@hd,p+M@(nk+R@np.array([50,6.]))
def head(c,L,t,refl=None,blink=0,gaze=(1,0)):
    """head in its own frame: neck joint at (0,0), face to +x. About 70 px high"""
    fill(c,smooth([(-22,-40),(-10,-62),(14,-68),(36,-58),(43,-42),(44,-30),(48,-17),(42,-13),(43,-5),(38,2),(36,12),(20,14),(2,4),(-8,2),(-20,-12)],100),D['skin'],7,.18,light=L)
    c.drawPath(ell(1,-22,5.5,8),pt(dk(D['skin'],.18)));c.drawPath(ell(2,-22,2.6,4.6),pt(dk(D['skin'],.36)));c.drawCircle(1,-11,2.6,pt('FFD766'))
    fill(c,smooth([(37,-54),(26,-73),(0,-80),(-24,-68),(-34,-44),(-30,-22),(-18,-12),(-9,-20),(-6,-34),(4,-41),(16,-52),(30,-58)],90),D['hair'],7,.28,light=L,extra=lambda c:[c.drawPath(poly(spline(q,14),False),ln(lt(D['hair'],w),2.6)) for q,w in(([(22,-66),(0,-70),(-22,-50)],.24),([(10,-55),(-8,-54),(-24,-36)],.16))])
    fill(c,ell(-27,-62,9,10),D['red'],3,.2,light=L)
    c.drawPath(poly(spline([(24,-37),(4,-35),(-14,-34),(-33,-36)],12),False),ln(D['dark'],6))
    fr=smooth([(20,-54),(38,-56),(52,-50),(57,-34),(55,-17),(44,-12),(34,-20),(20,-22),(15,-38)],60);fill(c,fr,D['trim'],3,.3,light=L);gl=smooth([(24,-49),(38,-50),(48,-45),(51,-33),(49,-22),(43,-19),(35,-26),(24,-28),(20,-38)],60)
    c.save();c.clipPath(gl,skia.ClipOp.kIntersect,True);c.drawPaint(pt(mixc(D['glass'],D['skin'],.62)))
    ex,ey=35,-37;eye=smooth([(ex-9,ey+1),(ex-2,ey-6.5),(ex+7,ey-4.5),(ex+9,ey+1),(ex+3,ey+5),(ex-5,ey+4)],40);c.save();c.clipPath(eye,skia.ClipOp.kIntersect,True);c.drawPaint(pt('FFFFFF'));gx,gy=gaze;c.drawPath(ell(ex+1+gx*4,ey+gy*3,4.3,5.4),pt('3B7A57'));c.drawPath(ell(ex+1.6+gx*4,ey+gy*3,2.3,3),pt('17152E'));c.drawCircle(ex+2.6+gx*4,ey-2+gy*3,1.3,pt('FFFFFF'))
    if blink>0:c.drawRect(skia.Rect.MakeLTRB(ex-14,ey-12,ex+14,ey-8+blink*15),pt(mixc(D['glass'],D['skin'],.72)))
    c.restore();c.drawPath(poly(spline([(ex-9.5,ey+1+blink*2),(ex-2,ey-6.5+blink*9),(ex+8,ey-4.5+blink*7)],14),False),ln('2A1840',2.6));c.drawPath(poly([(ex-9.5,ey+1+blink*2),(ex-13,ey-2+blink*3)],False),ln('2A1840',2));c.drawPath(poly(spline([(ex-10,ey-10),(ex-1,ey-13),(ex+8,ey-10)],12),False),ln(D['hair'],3.2))
    if refl:refl(c)
    c.drawPath(poly([(22,-20),(36,-56),(42,-56),(28,-18)]),pt('FFFFFF',.30));c.drawPath(poly([(46,-56),(49,-56),(37,-16),(34,-16)]),pt('FFFFFF',.22));c.restore()
    c.drawPath(tube([[40,0],[47,1]],[8,8.5],5),pt(D['dark']));fill(c,ell(49,1,8.5,10),'3A4C8C',3,.35,light=L);c.drawCircle(50,1,4.4,pt('B9C3D6'))
