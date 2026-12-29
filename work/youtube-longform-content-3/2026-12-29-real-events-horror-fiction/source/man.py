"""the explorer on land: side view. Feet are planted in the world (IK), backpack and head are rigid, ponytail is a soft chain in the wind."""
from lib import *
C=dict(jac='FFC93B',jac2='F2A92B',tro='2B3A73',boot='7A4A32',pack='22B8D0',skin='E9A57C',hair='5B2A86',hat='F7B733',band='23336B',dark='1A1B3A',red='FF5B4D')
LC=190.;BE=.60;L1=92.;L2=88.;HH=167.
def snap(x):n=round((x/LC-.05)*2)/2;return max(0,(n+.05)*LC)
def walk(d0,d1,t0,t1,r=.45):
    """distance walked: starts at d0, ends on a position with both feet on the ground"""
    d0,d1=snap(d0),snap(d1);T=t1-t0;r=min(r,T/2.01);v=(d1-d0)/(T-r)
    def f(t):
        q=min(max(t-t0,0),T)
        return d0+v*(q*q/2/r if q<r else q-r/2 if q<T-r else T-r-(T-q)**2/2/r)
    return f
def foot(X,k):
    ph=X/LC+k/2;n=math.floor(ph);u=ph-n;p0=(n-k/2)*LC+BE*LC/2
    if u<BE:return p0,0.,max(0,(u-.42)/.18)*.5
    w=(u-BE)/(1-BE);e=w*w*(3-2*w);return p0+LC*e,34*sin(pi*w)**.9,.5*(1-w)**2-.28*sin(pi*w)*w
def ik(a,b,l1,l2,s=1):
    v=b-a;d=min(np.linalg.norm(v),l1+l2-.5);h=math.atan2(v[1],v[0]);q=math.acos(max(-1,min(1,(l1*l1+d*d-l2*l2)/(2*l1*d))));e=a+l1*np.array([cos(h-s*q),sin(h-s*q)]);u=nz(b-a);return e,a+u*d
class Man:
    def __init__(s,x0,dist,ground=lambda x:0.,sc=1.,flip=1,pose=None,wind=(-70,60),warm=1.5,seed=5,cols=None,hatless=False):
        s.x0,s.d,s.g,s.s,s.flip,s.pose,s.wind=x0,dist,ground,sc,flip,pose or(lambda t:{}),wind;s.still=max(abs(dist(q)-dist(0.)) for q in(1.,3.,6.,10.,20.))<1;s.C={**C,**(cols or{})};s.hatless=hatless;s.t=-warm;s.F=[];g=np.random.default_rng(seed);s.n=8;s.L=g.uniform(95,140,s.n);s.off=np.linspace(-1,1,s.n);s.ph=g.uniform(0,.9,s.n);f=s.fr(s.t);r,d=s.roots(f);s.h=Chains(r,d,s.L,13,7.5,1.1,.42)
    def wx(s,l):return s.x0+s.flip*s.s*l
    def gy(s,l):return s.g(s.wx(l))/s.s
    def fr(s,t):
        P=dict(lean=.05,head=0.,arm=None,arm2=None,crouch=0.,hat=0.,sit=0.,blink=0.,gaze=(1,0),jump=0.);P.update(s.pose(t));X=s.d(t);v=(s.d(t+.02)-s.d(t-.02))/.04;m=min(1,abs(v)/160);ft=[]
        for k in(0,1):
            x,l,a=foot(X,k)
            if s.still:x=X+(x-X)*.42;l=a=0.          # someone who stands still stands, instead of stopping in the middle of a step
            ft.append((np.array([x-X,s.gy(x)-l-P['jump']-15]),a))
        base=(s.gy(X-45)+s.gy(X+45))/2;low=max(q[0][1] for q in ft);y=min(base-15,low)-HH-P['jump']+P['crouch']*78+4*sin(4*pi*X/LC+.6)*m+1.2*sin(t*2.1)
        slope=(s.gy(X+60)-s.gy(X-60))/120;le=P['lean']+.07*m-.25*slope;hip=np.array([-P['crouch']*26,y])
        if P['sit']:hip=np.array([-88.,s.gy(X)-106.]);ft=[(np.array([(8.,-8.)[k],s.gy(X)-15.]),0.) for k in(0,1)]          # on a chair: thighs level, shins upright, both feet on the floor
        R=rot(le);nk=hip+R@np.array([2,-112.]);return dict(P=P,X=X,m=m,ft=ft,hip=hip,le=le,R=R,nk=nk,ha=P['head']+.02*sin(t*1.6),t=t)
    def roots(s,f):
        R=rot(f['ha']+f['le']*.35);r=f['nk']+(R@np.stack([-27-abs(s.off)*2,-46+s.off*6],0)).T;d=(R@np.stack([-np.ones(s.n),.25+s.off*.3],0)).T;r=r+np.array([f['X'],0]);return r,d
    def step(s,dt):
        f=s.fr(s.t);r,d=s.roots(f);u=np.linspace(0,1,13);w=np.array([s.wind[0]*s.flip*(1+.35*sin(s.t*2.3)),s.wind[1]+16*sin(s.t*3.1)]);s.h.step(r,d,(.5*np.sin(2*pi*(1.1*s.t-.8*u[None])+s.ph[:,None])*u[None])/s.L[:,None]*2.0,dt,w*1.6);s.t+=dt
    def run(s,dur):
        while s.t<-1e-9:s.step(DT)
        for i in range(int(round(dur*FPS))+2):
            f=s.fr(s.t);f['hair']=s.h.p-np.array([f['X'],0]);s.F.append(f)
            for _ in range(SUB):s.step(DT)
        return s
def boot(c,p,a,h,L):
    c.save();c.translate(*map(float,p));c.rotate(math.degrees(a));fill(c,smooth([(-13,-14),(8,-16),(13,-3),(31,3),(36,14),(-15,15)],40),h,5,.28,light=L);c.drawPath(poly([(-16,13),(37,13),(37,18),(-16,18)]),pt(dk(h,.5)));c.restore()
def wear_(K,t):
    """what happened to this person: dirt, tear, wet, snow, frost, red (cold or sun), scratch, soot, patch, wrap (ankle); 0..1 or a function of time"""
    return {k:(v(t) if callable(v) else v) for k,v in (K.get('wear') or {}).items()}
def blot(c,p,a,b,h,al,g=0.):c.drawPath(smooth([(p[0]+cos(q)*a*(1+.28*sin(3*q+g)),p[1]+sin(q)*b*(1+.28*sin(2*q+g*2))) for q in np.linspace(0,2*pi,9,endpoint=False)],36),pt(h,al))
def rip(c,p,u,w,h,inner,k):
    """a small tear in cloth: open threads, the layer below is visible; u = direction of the tear"""
    u=nz(np.asarray(u,float));n=np.array([-u[1],u[0]]);Q=[(-1,0),(-.55,.75),(-.2,.45),(.2,1.),(.55,.5),(1,.1),(.5,-.6),(.1,-.35),(-.35,-.9)];P_=[tuple(np.asarray(p)+u*w*a+n*h*b*k) for a,b in Q];c.drawPath(poly(P_),pt(inner));c.drawPath(poly(P_),ln('3A2A3A',1.6,.55))
MUD,SNO='6E5236','F7FAFF'
def draw(c,f,d,bare=False,hold=None):
    K=dict(d.C);K.setdefault('man',not K.get('skirt'));wd_=1.13 if K['man'] else 1.;P=f['P'];Z=wear_(K,f['t']);zg=lambda k:Z.get(k,0.)
    if zg('wet')>0:
        for q in('jac','jac2','tro','hair','pack','hat'):K[q]=mixc(K[q],'1E2A4A',.26*zg('wet'))
    c.save();c.translate(float(d.wx(f['X'])),0);c.scale(d.s*d.flip,d.s);L=nz(np.array([LIGHT[0]*d.flip,LIGHT[1]]));far=lambda h:dk(h,K.get('fard',.24));same=lambda h:h;hip,R=f['hip'],f['R'];B=lambda x,y:hip+R@np.array([x,y],float)
    def lg(k,o,q):
        (ft,a)=f['ft'][k];h0=hip+np.array([o,0]);kn,an=ik(h0,ft,L1,L2,1);boot(c,an,a,q(K['boot']),L);fill(c,tube([h0,(h0+kn)/2,kn,(kn+an)/2,an+(kn-an)*.08],[26,23,18,16.5,13],28),q(K['tro']),7,.26,light=L,extra=(lambda c:legw(c,k,h0,kn,an,q)) if Z else None);zg('wrap')>0 and k==1 and [c.drawLine(*map(float,an+(kn-an)*(.06+.07*j)+np.array([-15,3])),*map(float,an+(kn-an)*(.06+.07*j)+np.array([15,-3])),ln(q('F4EEE2'),9)) for j in range(4)]
    def legw(c,k,h0,kn,an,q):
        m=zg('dirt');e=an-kn
        if m>0:[blot(c,kn+e*a+np.array([b,0]),w*(.6+.5*m),h_*(.6+.5*m),q(K.get('mud',MUD)),.85*min(1,m*1.5),k+a*9) for a,b,w,h_ in((-.02,8,13,11),(.38,-6,9,12),(.72,5,12,14),(.95,0,16,12))[:2+int(2.9*m)]]
        if zg('tear')>0:rip(c,kn+np.array([7,-1]),(e if k==0 else -e),13,10,q(K['skin']),zg('tear'))
        if zg('patch')>0 and k==0:p=h0+(kn-h0)*.62;c.drawPath(poly([tuple(p+np.array(a)) for a in((-9,-10),(12,-8),(11,11),(-10,9))]),pt(q(lt(K['tro'],.22))));c.drawPath(poly([tuple(p+np.array(a)) for a in((-9,-10),(12,-8),(11,11),(-10,9))]),ln(q('E9DFC6'),1.6,.7))
        if zg('snow')>0:[blot(c,an-e*(.04+.13*j)+np.array([6*(-1)**j,0]),9,7*zg('snow'),q(SNO),.9,j) for j in range(1+int(3*zg('snow')))]
    def armw(c,o,sh,e,h,q):
        m=zg('dirt');u=h-e
        if m>0:blot(c,e+np.array([0,4]),12*m+3,10*m+2,q(K.get('mud',MUD)),.8,o);blot(c,e+u*.62,9*m+2,6*m+2,q(K.get('mud',MUD)),.7,o+2)
        if zg('tear')>0 and o<0:w=e-sh;rip(c,sh+w*.62,w,15,9,q(lt(K['skin'],.1)),zg('tear'))
        if zg('patch')>0 and o<0:c.drawPath(poly([tuple(e+np.array(a)) for a in((-10,-9),(9,-11),(11,9),(-8,11))]),pt(q(lt(K['jac'],.25))));c.drawPath(poly([tuple(e+np.array(a)) for a in((-10,-9),(9,-11),(11,9),(-8,11))]),ln(q('E9DFC6'),1.6,.7))
        if zg('snow')>0:n=np.array([0.,-9]);[blot(c,sh+(e-sh)*a+n,11,6*zg('snow'),q(SNO),.95,a*9) for a in(.05,.4,.8)];blot(c,e+u*.5+n,11,5*zg('snow'),q(SNO),.9,1)
    def ar(o,ang,q,hand=None):
        sh=B(o,-96);l1,l2=58,54
        if hand is not None:e,h=ik(sh,hip+R@np.asarray(hand,float),l1,l2,-1)
        else:a=f['le']*-.0+pi/2+ang;e=sh+l1*np.array([cos(a),sin(a)]);b=a-.32-.25*max(0,-ang)-.12;h=e+l2*np.array([cos(b),sin(b)])
        v=nz(h-e);n=np.array([-v[1],v[0]]);fill(c,tube([h-v*2,h+v*8,h+v*17],[8.5,9.5,6],10),q(K['skin']),3,.2,light=L);c.drawPath(tube([h+v*4-n*5,h+v*13-n*10],[4,3]),pt(q(K['skin'])));fill(c,tube([sh,(sh+e)/2,e,(e+h)/2,h],[16.5*wd_,15.5*wd_,13.5*wd_,12.5*wd_,11*wd_],26),q(K['jac']),6,.22,light=L,extra=(lambda c:armw(c,o,sh,e,h,q)) if Z else None);fill(c,tube([h-v*7,h-v*1],[12,12],6),q(K.get('cuff',K['band'])),3,.3,light=L);return h+v*12
    sw=.55*sin(2*pi*f['X']/LC+.3)*f['m'];sway=.05*sin(f['t']*1.7)
    h2=ar(6,-sw+sway-.05,far,P['arm2']);lg(1,3,far)
    if not K.get('nopack'):
        pk=smooth([tuple(B(*q)) for q in((-14,-112),(-52,-108),(-64,-70),(-62,-22),(-46,-10),(-12,-12))],60);fill(c,pk,K['pack'],9,.25,light=L);c.drawPath(smooth([tuple(B(*q)) for q in((-34,-52),(-58,-50),(-58,-24),(-34,-22))],40),pt(dk(K['pack'],.18)));rl=tube([B(-26,-120),B(-56,-117)],[10,10],8);fill(c,rl,K['red'],4,.25,light=L)
        if zg('snow')>0:c.drawPath(tube([B(-20,-129),B(-40,-129),B(-60,-125)],[4,7*zg('snow'),4],12),pt(SNO))
        if zg('dirt')>0:c.save();c.clipPath(pk,skia.ClipOp.kIntersect,True);blot(c,B(-50,-26),15*zg('dirt')+3,11*zg('dirt')+2,MUD,.75,3);blot(c,B(-30,-70),8*zg('dirt'),9*zg('dirt'),MUD,.5,1);c.restore()
    lg(0,-3,same)
    def torw(c):
        m=zg('dirt')
        if m>0:blot(c,B(8,-22),14*m+3,11*m+2,MUD,.75,2);blot(c,B(-10,-60),9*m+2,12*m+2,MUD,.55,5);m>.6 and blot(c,B(16,-74),8,9,MUD,.6,1)
        if zg('tear')>0:rip(c,B(12,-38),f['R']@np.array([.5,1.]),14,8,dk(K['jac'],.55),zg('tear'))
        if zg('patch')>0:P_=[tuple(B(*q)) for q in((2,-36),(20,-34),(19,-14),(3,-16))];c.drawPath(poly(P_),pt(lt(K['jac'],.28)));c.drawPath(poly(P_),ln('E9DFC6',1.6,.7))
        if zg('snow')>0:c.drawPath(tube([B(-14,-114),B(2,-116),B(16,-112)],[6,8*zg('snow'),5],12),pt(SNO))
    if K.get('skirt') and P['sit']:fill(c,smooth([tuple(hip+np.array(q)) for q in((-26,-16),(20,-24),(72,-22),(104,-8),(112,44),(106,76),(66,78),(62,34),(20,26),(-26,24))],80),K['skirt'],9,.24,light=L)
    elif K.get('skirt'):q_=[f['ft'][k][0][0] if hasattr(f['ft'][k][0],'__len__') else f['ft'][k][0] for k in(0,1)];l_,r_=min(min(q_)-34,hip[0]-54),max(max(q_)+44,hip[0]+58);fill(c,smooth([tuple(hip+np.array(q)) for q in((-25,-14),(25,-14),(46,50))]+[(r_,hip[1]+150),(lerp(l_,r_,.6),hip[1]+158),(lerp(l_,r_,.4),hip[1]+158),(l_,hip[1]+150)]+[tuple(hip+np.array((-44,50)))],80),K['skirt'],9,.24,light=L)
    tor=smooth([tuple(B(*q)) for q in(((-20,-116),(17,-115),(33,-88),(32,-50),(29,-10),(28,14),(-25,14),(-26,-20),(-29,-60),(-29,-98)) if K['man'] else ((-14,-114),(12,-112),(25,-84),(26,-50),(23,-10),(26,14),(-24,14),(-22,-20),(-24,-60),(-22,-96)))],90)
    c.drawPath(tube([B(0,-104),f['nk']+np.array([6,-8])],[13,12],8),pt(dk(K['skin'],.15)));fill(c,tor,K['jac'],9,.22,light=L,extra=lambda c:[c.drawPath(poly([tuple(B(*q)) for q in((-40,-2),(40,-2))],False),ln(K['jac2'],5)),c.drawPath(poly([tuple(B(*q)) for q in((21,-120),(23,30))],False),ln(K['jac2'],4))]+([torw(c)] if Z else []))
    if not K.get('nopack'):c.drawPath(poly(spline([B(-13,-112),B(6,-106),B(8,-80),B(-12,-40)],20),False),ln(dk(K['pack'],.35),8))
    c.drawPath(poly([tuple(B(*q)) for q in((-16,-118),(14,-118),(17,-106),(-16,-104))]),pt(K['band']))
    ha=f['ha']+f['le']*.35;H=f['nk'];Rh=rot(ha)
    def strands(ix,h):
        for j in ix:fill(c,tube(f['hair'][j],np.interp(np.linspace(0,1,13),[0,.15,.5,1],[6,10,9.5,1.2]),30),h,4,.28,light=L)
    if not K.get('short'):strands((0,7,2,5),dk(K['hair'],.25));strands((1,6,3,4),K['hair']);c.drawPath(poly(spline(f['hair'][3],26)[3:20],False),ln(lt(K['hair'],.22),2.8))
    c.save();c.concat(skia.Matrix.MakeAll(Rh[0,0],Rh[0,1],H[0],Rh[1,0],Rh[1,1],H[1],0,0,1));face(c,nz(rot(-ha)@L),K,P,d.hatless);Z and facew(c,Z,K,d.hatless,f['t']);c.restore()
    if hold and getattr(hold,'under',None):hold.under(c,None,h2)
    h1=ar(-2,sw+sway,same,P['arm']);
    if hold:hold(c,h1,h2)
    c.restore();return f
def facew(c,Z,K,hatless,t):
    """the same on the head; the head stands at 0,0"""
    z=lambda k:Z.get(k,0.)
    if z('red')>0:c.drawPath(ell(24,-17,10,7),pt('E0605A',.42*z('red')));c.drawPath(ell(48,-23,6,5),pt('E0605A',.5*z('red')))
    if z('dirt')>.3:blot(c,(14,-8),8*z('dirt'),4.5*z('dirt'),MUD,.55,1);blot(c,(35,-49),6*z('dirt'),3.5,MUD,.4,3)
    if z('soot')>0:blot(c,(18,-10),10*z('soot'),6*z('soot'),'3A3036',.5,1);blot(c,(38,-14),6*z('soot'),4*z('soot'),'3A3036',.45,3)
    if z('scratch')>0:[c.drawLine(16+5*i,-20+3*i,23+5*i,-12+3*i,ln('C4524A',1.8,.8*z('scratch'))) for i in(0,1)]
    y=-66 if hatless else -90
    if z('snow')>0:c.drawPath(smooth([(-24,y+8),(-14,y-2-5*z('snow')),(8,y-6-6*z('snow')),(26,y-1-3*z('snow')),(30,y+8),(14,y+3),(4,y+7),(-10,y+3)] if not hatless else [(-30,-58),(-20,-74),(2,-84),(24,-76),(30,-66),(12,-70),(0,-66),(-14,-62)],50),pt(SNO,min(1,z('snow')*1.6)))
    if z('wet')>.4:
        for i in range(3):q=(t*.8+i*.37)%1;c.drawPath(ell((-24,8,44)[i],(-14,6,-4)[i]+52*q*q,2.3,4.6),pt('CFE6F8',.9*(1-q)))
def hat(c,L,K):
    if K.get('hk'):
        h,b,q=K['hat'],K['band'],K['hk'];c.save();c.translate(2,-6)
        if q=='bowler':fill(c,smooth([(-34,-52),(-32,-78),(-14,-96),(14,-97),(34,-80),(38,-52)],60),h,6,.22,light=L);c.drawPath(tube([[-34,-57],[2,-55],[38,-57]],6,14),pt(b));fill(c,smooth([(-52,-52),(-30,-55),(4,-52),(40,-55),(60,-52),(38,-44),(2,-43),(-32,-44)],60),h,3,.22,light=L)
        elif q=='fedora':fill(c,smooth([(-36,-54),(-34,-84),(-18,-100),(4,-92),(26,-101),(38,-82),(40,-54)],70),h,6,.22,light=L);c.drawPath(tube([[-36,-61],[2,-58],[40,-61]],9,14),pt(b));fill(c,smooth([(-58,-48),(-30,-56),(4,-53),(42,-56),(68,-45),(42,-44),(2,-43),(-34,-43)],60),h,3,.22,light=L)
        elif q=='cap':fill(c,smooth([(-38,-52),(-40,-74),(-12,-88),(24,-84),(42,-64),(40,-52)],60),h,6,.22,light=L);fill(c,smooth([(20,-56),(48,-56),(66,-46),(40,-46)],30),dk(h,.2),2,.2,light=L)
        elif q=='police':fill(c,smooth([(-34,-54),(-46,-78),(-10,-92),(30,-90),(50,-76),(40,-54)],60),h,6,.22,light=L);rect_=skia.Rect.MakeLTRB(-36,-62,42,-50);c.drawRect(rect_,pt(b));fill(c,smooth([(18,-54),(46,-54),(62,-44),(38,-45)],30),'17152E',2,.2,light=L);c.drawCircle(22,-73,8,pt('FFCD40'))
        elif q=='top':fill(c,smooth([(-34,-54),(-37,-122),(-30,-128),(32,-128),(39,-122),(37,-54)],60),h,6,.22,light=L);c.drawPath(tube([[-35,-62],[2,-60],[38,-62]],8,14),pt(b));fill(c,smooth([(-56,-52),(-30,-56),(4,-53),(40,-56),(62,-52),(38,-45),(2,-44),(-32,-45)],60),h,3,.22,light=L)
        elif q=='bonnet':fill(c,smooth([(-40,-20),(-46,-60),(-20,-92),(16,-90),(30,-72),(26,-54),(-2,-46),(-18,-18)],60),h,6,.22,light=L);c.drawPath(tube([[-34,-16],[-22,-50],[28,-60]],5,16),pt(b))
        elif q=='sailor':fill(c,smooth([(-36,-52),(-42,-76),(-6,-84),(34,-80),(42,-66),(38,-52)],60),h,6,.22,light=L);c.drawPath(tube([[-35,-56],[2,-55],[38,-56]],7,14),pt(b))
        elif q=='slouch':fill(c,smooth([(-34,-54),(-32,-88),(-6,-96),(24,-94),(36,-80),(38,-54)],60),h,6,.22,light=L);c.drawPath(tube([[-34,-60],[2,-57],[38,-60]],7,14),pt(b));fill(c,smooth([(-64,-58),(-30,-56),(4,-53),(42,-55),(72,-44),(42,-42),(2,-43),(-34,-44)],60),h,3,.22,light=L)
        elif q=='knit':fill(c,smooth([(-36,-48),(-34,-80),(-6,-96),(24,-90),(38,-70),(40,-48)],60),h,6,.22,light=L);fill(c,tube([[-37,-52],[2,-54],[40,-54]],[9,9,9],16),b,3,.2,light=L)
        c.restore();return
    if K.get('beanie'):c.save();c.translate(0,-6);c.drawCircle(-2,-96,12,pt(K['band']));fill(c,smooth([(-36,-46),(-35,-76),(-8,-94),(20,-91),(37,-72),(39,-50),(4,-50)],60),K['hat'],7,.2,light=L);fill(c,tube([[-37,-49],[0,-52],[40,-53]],[9,9,9],16),K['band'],3,.2,light=L);c.restore();return
    fill(c,smooth([(-34,-56),(-30,-84),(-8,-94),(20,-90),(32,-74),(34,-54)],60),K['hat'],7,.2,light=L);c.drawPath(tube([[-33,-60],[0,-57],[34,-58]],5.5,16),pt(K['band']));fill(c,smooth([(-62,-50),(-30,-57),(4,-55),(40,-57),(68,-46),(40,-47),(2,-46),(-34,-46)],70),K['hat'],4,.24,light=L)
def face(c,L,K,P,hatless=False):
    """K['man']: square jaw, short hair with sideburns, heavy brow, no earring and no lashes"""
    M_=K.get('man');fill(c,smooth([(-22,-40),(-10,-62),(14,-68),(36,-58),(43,-44),(43,-34),(55,-22),(46,-17),(47,-12),(44,-8),(46,-1),(43,9),(31,14),(8,10),(-7,3),(-20,-12)] if M_ else [(-22,-40),(-10,-62),(14,-68),(36,-58),(42,-44),(43,-34),(53,-23),(45,-18),(47,-12),(43,-8),(44,-3),(37,5),(20,10),(2,4),(-8,2),(-20,-12)],110),K['skin'],7,.18,light=L)
    c.drawPath(ell(1,-22,5.5,8),pt(dk(K['skin'],.18)));c.drawPath(ell(2,-22,2.6,4.6),pt(dk(K['skin'],.36)));None if M_ else c.drawCircle(1,-11,2.6,pt('FFD766'));M_ and not K.get('bd') and c.drawPath(smooth([(3,-8),(20,-3),(31,-1),(44,-1),(42,8),(31,13),(9,9),(-3,3)],50),pt(K['hair'],K.get('stub',.16)))
    sm_=P.get('smile',.6);fe,jo,sa,cu,re_,aw,fo=(P.get(k,0.) for k in('fear','joy','sad','curious','relief','awe','focus'));sm_=lerp(lerp(lerp(sm_,-2.1,sa),1.9,re_),-.6,max(cu,fo));cu=max(cu,aw);mo=max(fe,.85*aw);op=max(mo,jo)
    ge=re_
    if op<.98:c.drawPath(poly(spline([(45,-9-1.*ge),(39.5,lerp(-6+2*sm_,-5.2,ge)),(33.5,-5.2),(27.5,-9.8)] if ge>.5 else [(45,-9),(38,-6+2*sm_),(30,-8-3*sm_)],10),False),ln(dk(K['skin'],.5),2.6))
    if mo>.05:fe_,fe=fe,mo;c.drawPath(smooth([(46,-11),(39,-12.5),(32.5,-9),(33,-3.5),(39,-1.5),(45,-4)],40),pt('4A1A2E',min(1,fe*1.6)));c.drawPath(poly(spline([(44.5,-10.4),(39.5,-11.3),(35,-9.3)],8),False),ln('FFFFFF',1.8,min(1,fe*1.6)));fe=fe_
    if jo>.05:c.drawPath(smooth([(47,-12),(38,-10.5),(27.5,-13.5),(30,-5.5),(37,-1.5),(44.5,-4.5)],40),pt('4A1A2E',min(1,jo*1.6)));c.drawPath(poly(spline([(46,-10.8),(38,-9.3),(30,-11.3)],8),False),ln('FFFFFF',2.4,min(1,jo*1.6)))
    if K.get('mo'):fill(c,smooth([(47,-14),(38,-17),(27,-10),(24,-5),(34,-9),(44,-9)],30),K['mo'],2,.2,light=L)
    if K.get('bd'):fill(c,smooth([(-12,-20),(2,-12),(20,-8),(30,-3),(44,-2),(42,14),(24,24),(4,16),(-10,2)],50),K['bd'],4,.2,light=L)
    if K.get('gl'):c.drawCircle(34,-34,12,ln('17152E',3));c.drawLine(22,-35,0,-30,ln('17152E',3))
    M_ and fill(c,smooth([(-5,-40),(7,-42),(9,-28),(8,-15),(2,-14),(3,-26)],30),K['hair'],2,.2,light=L)
    fill(c,smooth([(36,-55),(27,-72),(0,-79),(-24,-67),(-34,-46),(-32,-26),(-23,-9),(-13,-10),(-10,-26),(-6,-38),(5,-43),(16,-52),(29,-54)] if M_ else [(35,-55),(26,-73),(0,-80),(-24,-68),(-34,-44),(-30,-22),(-18,-12),(-9,-20),(-6,-34),(4,-41),(16,-50),(28,-52)],90),K['hair'],7,.28,light=L);K.get('short') or fill(c,ell(-28,-46,8,10),K['red'],3,.2,light=L)
    if M_:[c.drawPath(poly(spline(q,8),False),ln(dk(K['hair'],.22),1.8,.8)) for q in([(24,-66),(4,-70),(-16,-60),(-25,-44)],[(26,-60),(8,-62),(-9,-52),(-17,-36)],[(-26,-34),(-23,-24),(-18,-16)])];fill(c,smooth([(20,-60),(26,-74),(38,-72),(42,-62),(34,-54),(26,-54)],30),K['hair'],3,.24,light=L)
    ex,ey=33,-34;eye=smooth([(ex-8,ey+1),(ex-2,ey-7-2.5*max(fe,.7*cu)),(ex+5,ey-6-2.5*max(fe,.7*cu)),(ex+8,ey+1),(ex+3,ey+5+1.5*fe-3*jo),(ex-4,ey+4+1.5*fe-3*jo)],40);gx,gy=P['gaze'];c.save();c.clipPath(eye,skia.ClipOp.kIntersect,True);c.drawPaint(pt('FFFFFF'));c.drawPath(ell(ex+1+gx*3,ey+gy*3,4,5.4),pt('3B7A57'));c.drawPath(ell(ex+1.4+gx*3,ey+gy*3,2.3,3.2),pt('17152E'));c.drawCircle(ex+2.4+gx*3,ey-2+gy*3,1.3,pt('FFFFFF'))
    b=max(P['blink'],.52*sa,re_)
    if b>0:c.drawPath(poly([(ex-14,ey-12),(ex+14,ey-12),(ex+14,ey-8+b*15-5*sa),(ex-14,ey-8+b*15+4*sa)]),pt(dk(K['skin'],.08)))
    c.restore();c.drawPath(poly(spline([(ex-8.5,ey+1+b*2+1.5*sa),(ex-2,ey-7+b*9-.5*sa),(ex+8,ey-4.5+b*7-4*sa)],14),False),ln('2A1840',2.1 if M_ else 2.6));M_ or c.drawPath(poly([(ex-8.5,ey+1+b*2),(ex-12,ey-2+b*3)],False),ln('2A1840',2))
    c.drawPath(poly(spline([(ex-10,ey-12+3.5*fe-1.5*jo+7*sa-4.5*cu-1.5*re_-1.5*fo),(ex-1,ey-15-2.*jo+1.5*sa-6*cu-2.*re_),(ex+8,ey-11-6*fe-1.5*jo-7.5*sa-3.5*cu-.5*re_+2.5*fo)],12),False),ln(dk(K['hair'],.12) if M_ else K['hair'],5.2 if M_ else 3))
    if not hatless and P['hat']<=0:hat(c,L,K)
