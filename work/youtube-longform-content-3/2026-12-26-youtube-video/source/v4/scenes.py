from sea import *
import oct,div,axo
from oct import Octo
from div import Diver
from axo import Axo
CUT=[0,2.95,6.85,9.2,16.1,18.4,23.55,27.1,29.9];YE='FFCD40';NV='14204A'
def at(c,cam,par=1.):c.translate(float(-cam[0]*par),float(-cam[1]*par))
def bignum(c,s,x,y,sz,t,h=YE,a=1.):
    """huge number that lands with a little bounce"""
    k=back(t/.38)
    if k<=0:return
    c.save();c.translate(x,y);c.scale(k,k);c.rotate((1-k)*-14);text(c,s,sz*.035,sz*.36+sz*.035,sz,dk(h,.45),a*.55);text(c,s,0,sz*.36,sz,h,a);c.restore()
def tag(c,n,name,t,out=9e9,y=930):
    k=sm(t/.4)*sm((out-t)/.22)
    if k<=0:return
    w=font(92).measureText(name);x=-w-420+k*(w+470);c.save();c.translate(x,y);c.drawPath(poly([(0,-78),(172,-78),(136,78),(0,78)]),pt(YE));c.drawPath(poly([(186,-78),(w+282,-78),(w+246,78),(150,78)]),pt(NV));text(c,n,78,46,130,NV);text(c,name,212,33,92,'FFFFFF',al='l');c.restore()
def label(c,s,x,y,t,sz=64,h=NV,bg='FFFFFF'):
    k=back(t/.3)
    if k<=0:return
    w=font(sz).measureText(s);c.save();c.translate(x,y);c.scale(k,k);r=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w/2-26,-sz*.62,w+52,sz*1.24),sz*.62,sz*.62);c.drawRRect(r,pt(bg));text(c,s,0,sz*.35,sz,h);c.restore()
def whale(c,x,y,s,h,t,flip=1,eye=None):
    c.save();c.translate(x,y);c.scale(s*flip,s);u=np.linspace(0,1,30);sw=np.sin(t*1.5-u*2.0)*u**2*46;P=np.stack([lerp(250,-330,u),sw-20*u],1);r=np.interp(u,[0,.05,.2,.4,.65,.85,1],[26,58,92,96,56,24,13]);tl=P[-1];a=.55*cos(t*1.5-2.0)
    c.drawPath(tube(P,r,44),pt(h));c.save();c.translate(*map(float,tl));c.rotate(math.degrees(-a)*.8);c.drawPath(smooth([(18,0),(-20,-16),(-86,-46),(-62,0),(-86,30),(-20,12)],50),pt(h));c.restore()
    f=.25*sin(t*1.2);c.save();c.translate(120,62);c.rotate(math.degrees(f)+25);c.drawPath(smooth([(26,-8),(-20,-22),(-122,34),(-96,52),(-10,26)],40),pt(dk(h,.12)));c.restore()
    if eye:c.drawCircle(206,8,7,pt(eye))
    c.restore()
def turtle(c,x,y,s,h,t,flip=1):
    c.save();c.translate(x,y);c.scale(s*flip,s);f=.45*sin(t*2.6);d=dk(h,.18)
    for px,py,a,l in((52,22,95,120),(-66,18,140,62)):c.save();c.translate(px,py);c.rotate(a+math.degrees(f)*(1 if l>100 else .5));c.drawPath(smooth([(0,-15),(l*.5,-20),(l,-4),(l*.6,16),(0,14)],36),pt(d));c.restore()
    c.drawPath(tube([[76,-4],[116,-14],[134,-14]],[20,19,17],12),pt(lt(h,.15)));c.drawPath(smooth([(100,6),(70,-42),(0,-62),(-72,-36),(-102,14),(-60,28),(0,34),(70,28)],70),pt(h))
    for q in((-52,-14),(0,-26),(50,-14)):c.drawPath(ell(*q,20,15),pt(dk(h,.12)))
    c.drawCircle(136,-20,4,pt('17152E'));c.restore()
def jelly(c,x,y,s,h,t,ph=0):
    c.save();c.translate(x,y);c.scale(s,s);k=.5+.5*sin(t*3+ph);w=86-16*k;hh=74+12*k
    for i in range(7):
        x0=lerp(-w*.75,w*.75,i/6);u=np.linspace(0,1,14);P=np.stack([x0*(1-.25*u)+(8+22*u)*np.sin(t*2.3+ph-u*4+i*.5)*u,14+u*(170+40*sin(i*2.1))],1);c.drawPath(tube(P,np.linspace(6 if i%2 else 9,1.4,14),24),pt(lt(h,.22),))
    c.drawPath(smooth([(-w,14),(-w*.92,-hh*.45),(0,-hh),(w*.92,-hh*.45),(w,14),(w*.5,24),(0,14),(-w*.5,24)],70),pt(h));c.drawPath(smooth([(-w*.6,-hh*.25),(-w*.4,-hh*.62),(0,-hh*.82),(-w*.2,-hh*.5)],30),pt(lt(h,.35)));c.restore()
def manta(c,x,y,s,h,t):
    c.save();c.translate(x,y);c.scale(s,s);f=sin(t*2.4)
    for sg in(-1,1):c.drawPath(smooth([(0,-52),(sg*70,-34-16*f),(sg*150,-14-62*f),(sg*212,14-104*f),(sg*140,34-34*f),(sg*60,48),(0,62)],60),pt(h));c.drawPath(tube([[sg*22,-48],[sg*30,-78],[sg*22,-90]],[9,7,4],8),pt(h))
    u=np.linspace(0,1,14);c.drawPath(tube(np.stack([12*np.sin(t*2.4-u*3)*u,50+u*190],1),np.linspace(8,1.5,14)),pt(h));c.drawPath(ell(0,2,40,46),pt(lt(h,.12)));c.restore()
def school(c,t,x,y,n,h,st,s=1.,v=-150,flip=-1,seed=3,dep=1.):
    g=np.random.default_rng(seed)
    for i in range(n):
        a,b,p,q=g.uniform(-300,300),g.uniform(-120,120),g.uniform(0,6),g.uniform(.8,1.15);fish(c,x+v*t*q*.5+v*t*.5+a+12*sin(t*1.1+p),y+b+16*sin(t*.9+p),s*q,h,t,p,.06*cos(t*.9+p),flip,st)
def reef(c,cam,t,front=True):
    hill(c,cam,.28,800,'1B77A8',90,.6);hill(c,cam,.48,910,'1F5F8B',64,2.9)
    c.save();at(c,cam,.72)
    for i in range(12):x=-300+i*330;coral(c,x+70*sin(i*3.),1010,mixc(['FF7BA5','8C6BF2','FFA94D'][i%3],'1F5F8B',.52),170+40*(i%3),i+20) if i%2 else rock(c,x,1020,'27679A',90+20*(i%4),i)
    c.restore();c.save();at(c,cam)
    for i in range(0,11,3):rock(c,-120+i*300+50*sin(i*5.),1050,'5B6FA8',110+20*(i%4),i)
    c.restore();hill(c,cam,1.,985,'F7B267',20,1,shade=13);c.save();at(c,cam)
    K=['FF7BA5','FFA94D','8C6BF2','FF5B7F','2FC4B2']
    for i in range(11):
        x=-120+i*300+50*sin(i*5.);z=1012+16*sin(i*2.)
        if i%3==0:fan(c,x+130,z+6,K[(i+2)%5],130,i)
        elif i%3==1:coral(c,x,z,K[i%5],230+50*(i%2),i+3)
        else:
            for j in range(3):weed(c,x+j*46,z+14,'18B08C',[330,430,260][j],t,i+j*.8)
    c.restore()
def front(c,cam,t):
    c.save();at(c,cam,1.7)
    for i in range(7):x=-420+i*1750;[weed(c,x+j*90,1230,'0E6E78',[620,820,540][j],t*.9,i*2+j,26) for j in range(3)]
    c.restore()
# ------------------------------------------------------------------------------------------------ shots
class S1:                                                    # wide: the diver glides over the reef, a whale far behind
    def __init__(s,D):
        s.d=Diver(lambda t:(520+250*t,380+46*t+16*sin(t*1.3)),lambda t:.19+.05*sin(t*1.3),1.12,kick=1.0).run(D);s.b=Bub(s.d.mouth,(-1.5,-.1,1.35,2.75),7,1.0)
    def draw(s,c,t,i):
        z=1.0+.05*t/3;c.translate(W/2,H/2);c.scale(z,z);c.translate(-W/2,-H/2);cam=(150*t,18*t);sheets(c,cam,t,'38C6D9','1579AE');rays(c,t,300,.16);whale(c,1500-70*t,330,1.15,'2795BE',t+1,-1);school(c,t,1750-cam[0]*.6,560,9,'FFE16B','FFA94D',.8,v=-60);reef(c,cam,t);c.save();at(c,cam);div.draw(c,s.d.F[i],s.d,gaze=(.6,.3),blink=max(0,1-abs(t-1.6)/.09));s.b.draw(c,t);c.restore();front(c,cam,t);specks(c,cam,t)
class S2:                                                    # close-up of the face, title
    def __init__(s,D):
        s.d=Diver(lambda t:(300*t,-14*t),lambda t:-.05+.02*sin(t*1.4),4.7,kick=.5,look=lambda t:.03*sin(t*1.1)-.10*sm((t-2.6)/.5),amp=.6).run(D);s.b=Bub(s.d.mouth,(-.5,1.15,2.75),8,3.0,rise=420)
    def draw(s,c,t,i):
        sheets(c,(260*t,0),t,'2FB9D2','15689E',-330,170);rays(c,t,200,.15);school(c,t,2050,300,7,mixc('FFE16B','2FB9D2',.45),None,1.1,-260,seed=8);school(c,t,2300,850,6,mixc('FF8A6B','15689E',.45),None,1.3,-300,seed=9)
        f=s.d.F[i];o=np.array(s.d.path(t));c.save();c.translate(float(150-o[0]),float(800-o[1]));gx=.8-1.1*sm((t-.5)/1.4)*(1-sm((t-2.5)/.3))
        def refl(c):
            for k in range(4):x=62-((t*22+k*13)%60);fish(c,x,-44+k%2*13+sin(t+k),.13,'FFFFFF',t*1.2,k,0,-1)
        div.draw(c,f,s.d,mask_reflect=refl,gaze=(gx,.15-.5*sm((t-2.6)/.4)),blink=max(0,1-abs(t-1.05)/.10,1-abs(t-2.5)/.10));s.b.draw(c,t);c.restore()
        k=t-.55
        if k>0:
            bignum(c,'TOP 10',1450,330,330,k);c.save();c.clipRect(skia.Rect.MakeXYWH(1040,470,900,330));e=sm((k-.55)/.35);e2=sm((k-1.0)/.35);text(c,'ANIMALS WITH',1450,560+(1-e)*150,112);text(c,'REAL SUPERPOWERS',1450,680+(1-e2)*260,112);c.restore()
        school(c,t,2700,980,5,'FFE16B','FFA94D',2.4,-640,seed=5);specks(c,(260*t,0),t,40)
class S3:                                                    # the octopus jets in
    def __init__(s,D):s.o=Octo((600,880),.62,1.45,period=1.15,power=1650,phase=.02,warm=3.0,turn=lambda t:.70-.16*t).run(D);s.g=np.random.default_rng(1);s.d=Diver(lambda t:(400+60*t,330+10*t),lambda t:.10,.62,kick=.8).run(D);s.b=Bub(lambda t:s.jet(t),(.02,.10,.18,1.17,1.25,1.33),6,1.6,rise=140,spread=1.6)
    def jet(s,t):f=s.o.F[int(min(max(t,0)*FPS,len(s.o.F)-1))];return f['pos']+rot(f['ang'])@np.array([-90,95])*1.45
    def draw(s,c,t,i):
        f=s.o.F[i];cam=np.array([(f['pos'][0]-560)*.45,(f['pos'][1]-880)*.5]);sheets(c,cam,t,'2FB9D2','14679E');rays(c,t,500,.14);bignum(c,'10',1370,430,860,t-.12,'FFCD40',.95);hill(c,cam,.3,880,'1B77A8',80,2.);c.save();at(c,cam,.5);div.draw(c,s.d.F[i],s.d);c.restore();hill(c,cam,.6,1010,'1F5F8B',50,.9);c.save();at(c,cam)
        for j in range(4):weed(c,-60+j*70,1180,'18B08C',420+60*(j%2),t,j)
        s.b.draw(c,t);oct.draw(c,f,1.45,look=(.7,-.1),blink=max(0,1-abs(t-1.35)/.09));c.restore();specks(c,cam,t);tag(c,'10','THE OCTOPUS',t-.45)
HT=[(-46,-122),(46,-122),(0,-146)]
def heart(c,x,y,s,h='D81E5B'):
    if s<=0:return
    q=skia.Path();q.moveTo(0,.95);q.cubicTo(-1.35,-.05,-1.0,-1.0,-.45,-.9);q.cubicTo(-.15,-.85,0,-.6,0,-.45);q.cubicTo(0,-.6,.15,-.85,.45,-.9);q.cubicTo(1.0,-1.0,1.35,-.05,0,.95);q.close();m=skia.Matrix.MakeAll(s,0,x,0,s,y,0,0,1);q.transform(m);c.drawPath(q,ln('FFFFFF',s*.24));fill(c,q,h,s*.16,.28);c.drawPath(ell(x-s*.42,y-s*.42,s*.17,s*.12,-.6),pt('FFFFFF',.8))
def flow(c,p,t,h,w,k=1.,sp=70,gap=17,n=70):
    """a vessel with drops of blood moving along it"""
    P=spline(np.asarray(p,float),n);d=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]);L=d[-1];m=max(2,int(n*k));c.drawPath(poly(P[:m],False),ln(dk(h,.35),w*1.5));c.drawPath(poly(P[:m],False),ln(h,w));x=(t*sp)%gap
    while x<L*k:c.drawCircle(float(np.interp(x,d,P[:,0])),float(np.interp(x,d,P[:,1])),w*.30,pt('FFFFFF',.95));x+=gap
class S4:                                                    # three hearts
    def __init__(s,D):s.o=Octo((0,0),0,1.0,period=2.6,power=230,phase=.9,warm=4,turn=lambda t:.03*sin(t*.8)).run(D)
    def draw(s,c,t,i):
        f=s.o.F[i];T=t+CUT[3];z=lerp(3.45,1.44,sm((T-13.05)/.9))+.03*t;cy=lerp(-128,42,sm((T-13.05)/.9));sheets(c,(40*t,-60*z),t,'2A9FC4','14507F',-330,190);rays(c,t,200,.10);p=f['pos'];c.save();c.translate(W/2,H/2);c.scale(z,z);c.translate(float(-p[0]*.95),float(-p[1]*.95-cy))
        b2=max(0,sin(2*pi*T*1.25))**3;b1=max(0,sin(2*pi*T*1.25-1.9))**3;tin=[T-9.75,T-9.95,T-10.18];g1=sm((T-11.0)/.7);g2=sm((T-13.35)/.6)
        def xr(c):
            w=smooth([(-40,-74),(-78,-122),(-72,-196),(0,-236),(72,-196),(78,-122),(40,-74),(0,-64)],90);k=sm((t-.05)/.35);c.drawPath(w,pt('FFD9CC',k));c.drawPath(w,ln('FFFFFF',3,k*.7))
            if g1>0:
                for sg in(-1,1):
                    fl=1+.05*sin(T*3)
                    for j in range(9):
                        u=j/8;y=-142-52*u;l=(19*sin(pi*(.15+.8*u)))*fl*g1
                        for q in(-1,1):c.drawPath(tube([[sg*52,y],[sg*52+q*l*.6,y-3],[sg*52+q*l,y-9]],[2.4,2.1,1.1],6),pt('FF7D93'))
                    flow(c,[(sg*18,-66),(sg*34,-84),(sg*46,-118)],T,'A9C6F2',5,g1);flow(c,[(sg*46,-126),(sg*51,-150),(sg*52,-198)],T,'A9C6F2',4.4,g1);flow(c,[(sg*50,-200),(sg*24,-206),(sg*9,-178),(0,-152)],T,'2F6BFF',4.6,sm((T-11.7)/.7))
            if g2>0:flow(c,[(0,-140),(0,-100),(0,-64),(0,20)],T,'2F6BFF',7,g2,90)
            for q,(x,y) in enumerate(HT):heart(c,x,y,(12.5 if q<2 else 19)*back(tin[q]/.35)*(1+(.20*b1 if q<2 else .22*b2)))
        oct.draw(c,f,1.0,look=(0,.1),blink=max(0,1-abs(t-1.9)/.09,1-abs(t-5.6)/.09),xray=xr,side=1)
        if g2>0:
            for j in range(8):
                if j in(2,5,7,0):
                    P=np.concatenate([[p+rot(f['ang'])@np.array([0,20.])],f['arms'][j][1:]]);k=sm((T-13.75-.05*j)/1.1)
                    if k>0:flow(c,P,T,'2F6BFF',4.6,k,95,22,60)
        c.restore();k=1-sm((T-13.0)/.3)
        if T<13.3:
            for q,(x,y) in enumerate(((420,400),(1500,400),)):
                kk=T-11.55-q*.12
                if kk>0 and k>0:c.save();c.translate(x,y);c.scale(k,k);c.drawPath(tube([[0,0],[(330 if q==0 else -330),36]],5),pt('FFFFFF'));label(c,'GILLS',0,0,kk,84);c.restore()
        if T>14.35:label(c,'BODY',1610,640,T-14.35,96)
        kk=back((T-9.9)/.35)*(1-sm((T-11.0)/.25))
        if kk>0:c.save();c.translate(1590,560);c.scale(kk,kk);text(c,'3',0,130,420,YE);text(c,'HEARTS',0,250,120);c.restore()
        specks(c,(0,0),t)
def lake(c,cam,t):
    sheets(c,cam,t,'8FDDBB','23787E',-260,150);rays(c,t,300,.18,'FFF7C8');hill(c,cam,.3,800,'3A9A8C',80,1.2);c.save();at(c,cam,.55)
    for i in range(16):weed(c,-200+i*190,1040,mixc('2F8F6B','23787E',.35),[420,560,340,640][i%4],t*.8,i*1.3,16)
    c.restore();hill(c,cam,.55,930,'2C7F7A',50,.3);c.save();at(c,cam)
    for i in range(12):x=-100+i*330;rock(c,x,1010,'5F8C86' if i%2 else '7C8A78',90+24*(i%3),i+30)
    c.restore();hill(c,cam,1.,945,'C99E6B',7,.4,.004,shade=12)
class S5:                                                    # the axolotl walks in
    def __init__(s,D):s.a=Axo(400,lambda x:1000.,170,2.6);s.a.T=1.1;s.a.run(D)
    def draw(s,c,t,i):
        cam=(-110+50*t,0);lake(c,cam,t);bignum(c,'9',1420,390,820,t-.12);c.save();at(c,cam);axo.draw(c,s.a.F[i],s.a,blink=max(0,1-abs(t-1.5)/.10));
        for j in range(5):weed(c,1650+j*70,1130,'1F8F68',[520,380,600,430,560][j],t,j*1.4,18)
        c.restore();specks(c,cam,t,60,h='FFF7C8');tag(c,'9','THE AXOLOTL',t-.45,y=170)
class S6:                                                    # a lost leg grows back: bud, bone, muscle, skin
    def __init__(s,D):s.a=Axo(0,lambda x:0.,0,1.0).run(D)
    def draw(s,c,t,i):
        T=t+CUT[5];z=lerp(4.5,5.0,sm(t/5.2));lake(c,(600+6*t,-200),t);c.save();c.translate(W/2,H/2);c.scale(z,z);c.translate(-128,34);f=s.a.F[i]
        g=sm((T-19.35)/1.75);bo=sm((T-20.55)/1.35);mu=sm((T-22.05)/.75);sk=sm((T-22.95)/.4);wig=.09*sin((T-23.0)*13)*sm((T-23.0)/.1)*(1-sm((T-23.45)/.1))
        def armfn(c,w,sc):
            L=LIGHT;R0=axo.X['b'];h=w(98,10);e=w(103,51);wr=w(139,60);P=spline([h,(h+e)/2+[-3,0],e+[0,1],(e+wr)/2+[0,2],wr],40);k=lerp(.30,1,g);m=max(3,int(40*k));r=np.interp(np.linspace(0,1,40),[0,.3,.5,.8,1],[18,14.5,12,10,9.5]);hand=max(0,(g-.62)/.38);op=lerp(.42,1,max(sk,1-sm((T-19.35)/.3)))
            tip=P[m-1];body=tube(P[:m],r[:m]);F=[]
            for j in range(4):a=-.62+j*.50+wig*(1 if j%2 else -1);F.append((wr+np.array([cos(a),sin(a)])*7,wr+np.array([cos(a),sin(a)])*(7+[17,23,22,16][j]*hand)))
            if hand>0:
                body.addPath(tube([wr,wr+np.array([.96,.2])*6],[9.5,10*min(1,hand*2)],6))
                for a_,b_ in F:body.addPath(tube([a_,(a_+b_)/2,b_],[4.6,4.0,3.3],10))
            if op<1:c.drawPath(body,pt('FFFFFF',.35*(1-op)+.1))
            c.saveLayerAlpha(None,int(255*op));fill(c,body,R0,3.5,.18);c.restore()
            if sk<1:
                q=1-sk;c.saveLayerAlpha(None,int(255*q))
                def bone(a,b,rr,k):
                    if k<=0:return
                    b=a+(b-a)*k;c.drawPath(tube([a,(a+b)/2,b],[rr*1.5,rr,rr*1.5],14),pt('C9B79A'));c.drawPath(tube([a-[.5,.7],(a+b)/2-[.5,.7],b-[.5,.7]],[rr*1.25,rr*.78,rr*1.25],14),pt('FFF6E0'))
                n=np.array([.24,-.97]);kk=lambda a,b:min(1,max(0,(bo-a)/(b-a)));bone(h+[-1,-1],e+[-1,-2],3.0,kk(0,.35));bone(e+n*2.5+[3,-1],wr+n*2.8,1.9,kk(.3,.65));bone(e-n*3+[3,-1],wr-n*2.6,1.9,kk(.3,.65))
                if bo>.62:
                    for x,y in((-2.6,1),(2.2,1.6),(0,-2.4)):c.drawCircle(float(wr[0]+x),float(wr[1]+y),2.0*kk(.62,.75),pt('FFF6E0'))
                    for a_,b_ in F:md=(a_+b_)/2;bone(a_,md,1.2,kk(.7,.85));bone(md+(b_-a_)*.06,b_,1.0,kk(.82,1))
                if mu>0:
                    def mus(a,b,off,rr,k):
                        d=nz(b-a);nn=np.array([-d[1],d[0]]);u=np.linspace(0,1,14);Q=a+(b-a)*(u*k)[:,None]+nn*(off*np.sin(pi*u))[:,None];path=tube(Q,rr*(.25+.75*k)*np.sin(pi*np.clip(u*.9+.05,0,1))**.7+.5);fill(c,path,'D9384F',1.4,.25)
                        for v in(-.4,.35):c.drawPath(poly((Q+nn*(rr*v*np.sin(pi*u))[:,None])[1:-1],False),ln('F27C86',.8*k))
                    for a,b,o,rr in((h,e,-5.5,5.6),(h+[1,2],e,5,4.8),(e+[0,-1],wr,4.6,4.4),(e,wr,-4.4,4.0)):mus(a,b,o,rr,mu)
                    for a_,b_ in F:mus(wr,a_+(b_-a_)*.4,0,1.7,mu)
                c.restore()
            if T<19.6:c.drawPath(ell(*tip,3,3),pt('FFFFFF',.0))
        axo.draw(c,f,s.a,blink=max(0,1-abs(t-1.0)/.10,1-abs(t-4.75)/.12),armfn=armfn,far=False);c.restore()
        q=1-sm((T-22.9)/.25)
        for nm,t0,t1,x,y in(('BONE',21.2,22.12,1420,850),('MUSCLE',22.2,23.05,1440,850)):
            if t0<T<t1:label(c,nm,x,y,min(T-t0,(t1-T)*2.2),100)
        if T>23.05:
            for j in range(9):a=j*2*pi/9;d=70+230*sm((T-23.05)/.45);c.save();c.translate(1010+cos(a)*d*1.1,850+sin(a)*d);r=40*sm((T-23.08)/.16)*(1-sm((T-23.25)/.3));c.drawPath(poly([(0,-r*1.7),(r*.4,-r*.4),(r*1.7,0),(r*.4,r*.4),(0,r*1.7),(-r*.4,r*.4),(-r*1.7,0),(-r*.4,-r*.4)]),pt('FFFFFF'));c.restore()
        specks(c,(0,0),t,50,h='FFF7C8')
class S7:                                                    # up, past the other numbers
    def __init__(s,D):s.d=Diver(lambda t:(34*sin(t*1.3),-430*t),lambda t:-1.36+.05*sin(t*1.3),1.05,kick=1.5,amp=1.2,look=.10).run(D);s.b=Bub(s.d.mouth,(-.9,.2,1.3,2.4,3.2),8,1.0,rise=560)
    def draw(s,c,t,i):
        e=(t+.12*t*t)/(3.55+.12*3.55**2);cy=-4550*e;k=sm(e*1.05);sheets(c,(0,cy*.10),t,mixc('0C2C62','5ED8E2',k),mixc('071A42','1F93C0',k),-420,190);rays(c,t,300,.03+.2*k)
        M=[('8',1450,150,lambda x,y:jelly(c,x,y,1.5,'B7A2FF',t)),('7',480,-700,lambda x,y:turtle(c,x,y,1.7,'2F9E84',t,1)),('6',1450,-1500,lambda x,y:[fish(c,x+j*120-120,y+50*sin(j*2),2.0,'FFB347',t,j,0,-1,'FFFFFF') for j in range(3)]),('5',470,-2350,lambda x,y:manta(c,x,y,1.5,'2B4C9B',t)),('4',1460,-3200,lambda x,y:whale(c,x,y,1.0,'2A6FB0',t,-1,'FFFFFF')),('3',480,-3980,None),('2',1450,-4560,None)]
        for n,x,y,fn in M:
            yy=y-cy+300
            if -500<yy<1600:
                text(c,n,x,yy+190,560,YE,.95)
                if fn:fn(x+(40 if x<900 else -110),yy+40)
                else:text(c,'?',x+(250 if x<900 else -250),yy+150,360,'FFFFFF',.9)
        o=np.array(s.d.path(t));c.save();c.translate(float(W/2-o[0]*0),float(640-o[1]));s.b.draw(c,t);div.draw(c,s.d.F[i],s.d,gaze=(.9,0),blink=max(0,1-abs(t-1.7)/.09));c.restore();specks(c,(0,cy*.6),t,80)
class S8:                                                    # something huge comes past
    def __init__(s,D):s.d=Diver(lambda t:(430+46*t,760-8*t),lambda t:-.20-.10*sm(t/1.5),1.25,kick=.7,amp=.7,look=lambda t:-.05-.30*sm((t-.5)/.6)).run(D);s.b=Bub(s.d.mouth,(-.4,.9,2.1),8,1.1)
    def draw(s,c,t,i):
        z=1+.06*sm(t/2.8);c.translate(W/2,H/2);c.scale(z,z);c.translate(-W/2,-H/2);sheets(c,(30*t,0),t,'5ED8E2','1F86B8');rays(c,t,200,.22);x=lerp(1500,300,sm(t/2.3));B='123A66';h2='1A4B7C'
        c.save();c.translate(x-300,0);u=np.linspace(0,1,40);P=np.stack([lerp(620,3300,u),330+70*np.sin(u*3+t*.5)-60*u],1);r=np.interp(u,[0,.03,.1,.25,.6,1],[60,170,270,330,330,300]);body=tube(P,r,260);fill(c,body,B,0,extra=lambda c:[c.drawPath(tube(P+np.array([0,1.])*(r*.72)[:,None],r*.42),pt(h2))]+[c.drawCircle(float(P[j,0]),float(P[j,1]-r[j]*(.30+.35*((j*7)%5)/4)),13+(j*5)%14,pt(h2)) for j in range(6,40,2)]);c.drawPath(poly(spline([(585,450),(700,480),(830,470),(930,430)],20),False),ln('0B2546',9))
        k=sm((t-1.25)/.4)*(1-max(0,1-abs(t-2.35)/.10));ex,ey=905,270;c.drawPath(ell(ex,ey,84,76),pt(h2));c.save();c.clipPath(ell(ex,ey,66,58*max(.03,k)),skia.ClipOp.kIntersect,True);c.drawPaint(pt('FFE9A8'));gx=-20;c.drawCircle(ex+gx,ey+14,47,pt('FFB52E'));c.drawPath(ell(ex+gx,ey+14,14,40),pt('0B1330'));c.drawCircle(ex+gx+16,ey-6,9,pt('FFFFFF'));c.restore();c.drawPath(ell(ex,ey,66,58*max(.03,k)),ln('0B2546',7));c.restore()
        school(c,t,620,300,6,'FFE16B','FFA94D',.8,-260,seed=12);c.save();div.draw(c,s.d.F[i],s.d,gaze=(.8,-.7),blink=max(0,1-abs(t-.45)/.09));s.b.draw(c,t);c.restore();bignum(c,'1?',1500,800,520,t-.95);specks(c,(30*t,0),t)
SH=[S1,S2,S3,S4,S5,S6,S7,S8]
def wipe(c,u,h1,h2):
    """a wave of colour sweeps across: u 0..1, screen covered around .5"""
    for h,o in((h1,0.),(h2,.09)):
        x0,x1=lerp(-300,W+500,sm((u-o)/.5)),lerp(-300,W+500,sm((u-.42-o*.0+(.0 if o else .06))/.5));y=np.arange(-40,H+81,30.);wv=lambda x:np.stack([x+60*np.sin(y*.006+x*.002),y],1)
        if x0>x1+1:c.drawPath(poly(np.concatenate([wv(x1),wv(x0)[::-1]])),pt(h))
