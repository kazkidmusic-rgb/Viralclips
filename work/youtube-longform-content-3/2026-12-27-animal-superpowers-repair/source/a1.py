import shr
from base import *
# ================================================================ opening
WIN=[(0,'8FA9CC'),(170,'A9BEDB'),(330,'C3D3E8'),(480,'DCE6F2')];SPR=[(0,'8FD0EE'),(170,'AEE0F0'),(330,'CDEDE9'),(480,'E9F5DA')]
def forest(c,t,k,cam=0.,gy=800,dens=1.):
    """k 0 winter .. 1 spring"""
    sky(c,land.lerpsky(WIN,SPR,k));g=np.random.default_rng(7)
    for L,(h,sp,w,par) in enumerate((('B3BFD6',.5,26,.1),('8E9CBC',.8,38,.25),('5F6B8C',1.2,58,.45))):
        for i in range(int(11-2.4*L)):
            x=(i*250/(1-.12*L)+g.uniform(-60,60)-cam*par)%2500-250;b=mixc(h,('A9C4A0','7F9C78','6B5A4B')[L],k);c.drawPath(tube([[x,gy+40],[x+g.uniform(-14,14),300],[x+g.uniform(-30,30),-60]],[w,w*.8,w*.6],16),pt(b))
            for j in range(3):y=g.uniform(80,420);sd=g.choice([-1,1]);c.drawPath(tube([[x,y],[x+sd*w*3.2,y-w*2.]],[w*.32,w*.1]),pt(b));(k<.6) and c.drawPath(tube([[x+sd*w*.8,y-w*.7],[x+sd*w*2.8,y-w*2.]],[w*.18,w*.10]),pt('F4F8FF',1-k*1.6))
            if k>.2 and L<2:c.drawCircle(x,g.uniform(-40,90),w*4.2*k,pt(('B9DDA0','93C47C')[L],.9))
    x=np.arange(-40,W+81,30.);y=gy+16*np.sin((x+cam)*.004)+7*np.sin((x+cam)*.011);c.drawPath(poly(np.concatenate([np.stack([x,y],1),[[W+80,H+300],[-40,H+300]]])),pt(mixc('EEF4FD','8A6B4C',k)))
    c.drawPath(poly(np.concatenate([np.stack([x,y+70+12*np.sin(x*.006)],1),[[W+80,H+300],[-40,H+300]]])),pt(mixc('DCE6F5','7A5C40',k)))
    for i in range(int(34*dens)):
        X=g.uniform(-60,2000);Y=gy+g.uniform(34,270);kk=min(1,.35*(i%3==0)+k*1.2);
        if kk>.05:leaf(c,X,Y,.6+.5*(Y-gy)/270,g.uniform(-.4,.4),mixc('B9774A',('C98A4B','A9633A','D2A25A')[i%3],1.) if kk>.5 else mixc('D9DDE8','B9774A',kk))
def hopper(T,t0,x0,y0,dx,h,D=.62):
    """one jump: x,y,hop,rot"""
    u=min(1,max(0,(T-t0)/D));cr=hump((T-t0+.16)/.32)*(T<t0+.16);k=sin(pi*u)**.6 if 0<u<1 else 0;return x0+dx*u,y0-h*4*u*(1-u),k,(.62*(1-2*u) if 0<u<1 else 0),cr
@shot(0)
def frozen(c,t,T):
    a=wd(0,'and then hop');k=sm((T-a+1.0)/1.6);cam_(c,1.02+.05*sm(t/8),1000,640,960,620);forest(c,t,k);x,y,hp,ro,_=hopper(T,a+.95,1010,880,1300,420,.75);ic=1-pv(T,a-.55,1.0);land.sh(c,x,890,190*(1-.5*hp),.18)
    if k<1:c.drawPath(smooth([(720,930),(790,876),(1000,862),(1240,874),(1330,930)],50),pt('FFFFFF',1-k))
    frog(c,x,y,1.55,t,1,hp,ro,ic,op=0 if T<a+.25 else 1-bl(T,a+.62),br=1-min(1,ic*3),dn=.35*(ic>0)*ic)
    if k<1:c.drawPath(smooth([(700,980),(760,908),(900,884),(1010,902),(1130,888),(1290,914),(1370,985),(1000,1030)],60),pt('F4F8FF',1-k))
    for i in range(3):
        q=(T-a+1.1-.4*i)/.5
        if 0<q<1:drop(c,1150+40*i,700+180*q*q,11)
    snowfall(c,t,80,k=1-pv(T,a-.9,1.2))
@shot(v(1)-.2)
def oldyoung(c,t,T):
    a=wd(1,'and then');cam=(0,60*t);sheets(c,cam,t,'2C6FB8','0E2A66');rays(c,t,500,.12);b=pv(T,a-.55,.8);y=lerp(420,760,sm((t-.6)/2.1))+10*sin(t*2)*(1-b);x=960+18*sin(t*1.4);specks(c,cam,t,60)
    hill(c,cam,.2,1010,'1B3E7E',26,.6);rock(c,980,960,'2A5596',150,3);p=(T-a-.35)/1.2
    if p<=0 or b<1:jelly(c,x,y,1.7,t,old=1-.0*b,ball=b,r=.10*sin(t))
    if p>0:c.save();polyp(c,980,850,1.55,t,p);c.restore();1-p*2>0 and jelly(c,x,y,1.7*(1-min(1,p*2)),t,ball=1);spark(c,980,700,T-a-.4,'FFE3A0',R=260)
def earth(c,t,x=960,y=1980,R=1300,lon=30):globe(c,x,y,R,lon+t*2.2,18)
def capsule(c,x,y,s,k,tuns=1,t=0.,lid=True,r=0.):
    """a metal tray with a lid; k opens it"""
    at(c,x,y,s,1,r)
    def lid_():
        th=k*1.75;ry=abs(62*cos(th))+165*sin(th);yy=-22+62*cos(th)-165*sin(th);fill(c,ell(0,yy,330,ry),'A9B2C9',7,.2);c.drawPath(ell(0,yy,250,ry*.76),pt('B9C1D4' if k<.5 else '98A2BC'));c.drawPath(ell(0,yy,90,ry*.28),pt('FFCD40'))
    if lid and k>.4:lid_()
    fill(c,smooth([(-330,40),(-330,150),(-280,190),(280,190),(330,150),(330,40)],60),'8A93AD',14,.22);fill(c,ell(0,40,330,62),'C6CDDD',0,0);c.drawPath(ell(0,42,288,48),pt('2B3358'));return_=None
    g=np.random.default_rng(2)
    for i in range(tuns if k>.12 or not lid else 0):
        X=0 if tuns==1 else lerp(-190,190,i/(tuns-1));tardi(c,X,66+(0 if tuns==1 else 8*(i%2)),.62 if tuns==1 else .34,0,1,curl=1)
    if lid and k<=.4:lid_()
    for i in range(3):c.drawCircle(-140+140*i,146,13,pt((YE,CY,'FF6A5E')[i]))
    c.restore()
@shot(v(2)-.2)
def space0(c,t,T):
    grad(c,'0B1236','1B2766');stars(c,t);earth(c,t);x=960+20*sin(t*.5);cam_(c,1+.05*t,x,560,960,560);k=sm((T-wd(2,'open space')+.2)/1.1);capsule(c,x,520+10*sin(t*.9),1.35,k,1,t,r=.05*sin(t*.6));ntext(c,'OPEN SPACE',1665,360,88,CY,back((T-wd(2,'open space'))/.4))
def dish(c,t,wet,y=760):
    grad(c,'CFE6F2','F3F8FB');rect(c,-20,y+120,W+40,600,'DCE5EC');rect(c,-20,y+120,W+40,14,'C2D0DC');fill(c,ell(960,y+70,760,150),'BFD6E4',16,.12);c.drawPath(ell(960,y+48,740,132),pt('EAF5FB'));wet>0 and c.drawPath(ell(960,y+56,560*wet,92*wet),pt('8FD8F2',.75))
@shot(wd(2,'and it came'))
def back0(c,t,T):
    dish(c,t,sm((t-.35)/.5));k=1-sm((t-.55)/.9);tardi(c,960+max(0,t-1.4)*60,836,1.7,t,1,max(0,t-1.4)*.7,k,wake=1 if t>.6 else 0)
    if t<.36:drop(c,960,-60+2000*t,34)
    spark(c,960,650,t-.36,'FFFFFF',R=420)
@shot(v(3)-.2)
def nomagic(c,t,T):
    i=0 if T<v(4)-.2 else 1 if T<v(5)-.2 else 2;B=((('5B3FA8','6A4DBB')),(('C8445A','D6566B')),(('1E9E8C','2BB09D')))[i];c.drawPaint(pt(B[0]));u=T-(v(3+i)-.2)
    for j in range(12):a=j*pi/6+t*.15;c.drawPath(poly([(960,560),(960+cos(a)*1500,560+sin(a)*1500),(960+cos(a+.26)*1500,560+sin(a+.26)*1500)]),pt(B[1]))
    k=back(u/.3);c.save();c.translate(960,560);c.scale(k,k)
    if i==0:
        c.rotate(-34+10*sin(u*9));limb(c,[(-330,0),(200,0)],[24,24],'2A2350',6);limb(c,[(200,0),(300,0)],[25,25],'FFFFFF',6);limb(c,[(-330,0),(-250,0)],[25,25],'FFFFFF',6);[c.drawPath(poly([(330+90*cos(a)*(1 if j%2 else .38),90*sin(a)*(1 if j%2 else .38)) for j,a in enumerate(np.linspace(0,2*pi,9)[:-1])]),pt(YE))]
    elif i==1:
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-290,-90,580,330),22,22),pt('2A2350'));[c.drawPath(poly([(-250+j*150,-60),(-180+j*150,-60),(-220+j*150,10),(-290+j*150,10)]),pt('FFFFFF')) for j in range(4)];c.save();c.translate(-290,-100);c.rotate(-24*abs(cos(min(u,.5)*6)));c.drawRect(skia.Rect.MakeXYWH(0,-74,580,70),pt('2A2350'));[c.drawPath(poly([(20+j*150,-70),(90+j*150,-70),(130+j*150,-8),(60+j*150,-8)]),pt('FFFFFF')) for j in range(4)];c.restore();text(c,'FX',0,205,190,YE)
    c.restore()
    if i<2:crossed(c,960,560,330,u-.5)
    else:
        for s_ in(0,1):
            for j in range(26):
                y=120+j*36;a=j*.42+u*2.4+s_*pi;x=960+cos(a)*190;z=sin(a)
                if s_==0 and j%2==0:c.drawPath(tube([[960+cos(a)*190,y],[960-cos(a)*190,y]],9*k),pt(('FFCD40','FF8A6B','BFF3FF')[j//2%3]))
                c.drawCircle(x,y,(20+6*z)*max(0,k),pt('FFFFFF' if s_ else 'BFF3FF'))
        check(c,1430,560,120,(u-.45)/.4,'FFFFFF')
NM=['','TARDIGRADE','JELLYFISH','WOOD FROG','AXOLOTL','PISTOL SHRIMP','GODWIT','OCTOPUS','BEETLE','ELECTRIC EEL','GECKO']
def mini(c,n,x,y,t,s=1.,sil=None):
    """one animal, small, doing its trick"""
    c.save();c.translate(x,y);c.scale(s,s)
    if sil:c.saveLayer(None,skia.Paint(ColorFilter=skia.ColorFilters.Blend(col(sil),skia.BlendMode.kSrcIn)))
    if n==10:gecko(c,0,0,.44,-pi/2+.2*sin(t),t*1.6,t=t)
    if n==9:eel(c,swim(130,0,280,t,14),.62,t)
    if n==8:beetle(c,10,60,.9,t,w=t*2)
    if n==7:octo(c,0,60,.36,t,h=('D9583E','E9A23B','6E9E5A','8E6BD0')[int(t*1.2)%4] if not sil else 'D9583E')
    if n==6:flyer(c,0,10,.52,t)
    if n==5:shr.shrimp2(c,-50,70,.5,t,op=6+38*abs(sin(t*1.6)),lift=.3,look=1)
    if n==4:axo(c,50,60,.52,t,w=t*.4,h='F6B7C0',gl='E8587A',gold=False)
    if n==3:u=(t*.7)%1;frog(c,0,80-(110*4*u*(1-u) if u<1 else 0)*.8,.75,t,1,hop=sin(pi*u)**.6 if .05<u<.95 else 0,rot_=.5*(1-2*u) if .05<u<.95 else 0)
    if n==2:jelly(c,0,-10,.62,t)
    if n==1:tardi(c,0,60,.55,t,w=t*.35)
    if sil:c.restore()
    c.restore()
@shot(v(6)-.2)
def doors(c,t,T):
    z=sm((T-v(7)-.3)/1.5);cx,cy=lerp(960,1632,z),lerp(540,770,z);cam_(c,lerp(1,2.5,z),cx,cy);c.drawPaint(pt('1B2A6B'));[c.drawPath(poly([(j*190+t*30,-20),(j*190+80+t*30,-20),(j*190-420+t*30,1100),(j*190-500+t*30,1100)]),pt('22337C')) for j in range(-3,16)]
    for i in range(10):
        n=10-i;x=288+336*(i%5);y=310+460*(i//5);k=sm((t-.25-.16*i)/.4);w,h=290,400;c.save();c.translate(x,y);cs=cos(pi*k);c.scale(max(.02,abs(cs)),1);r=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w/2,-h/2,w,h),26,26);c.drawRRect(r,pt('FFF3CF' if k>.5 else YE))
        if k>.5:
            if n>1:c.scale(-1 if cs<0 and False else 1,1);mini(c,n,0,-26,t,.78,sil='2A3A80')
            else:c.drawCircle(0,-10,5,pt('2A3A80'));z>.3 and c.drawCircle(0,-10,26+60*((t*.8)%1),ln('FF5B4D',4,1-((t*.8)%1)))
            text(c,str(n),0,170,92,NV)
        else:text(c,'?',0,70,240,NV)
        c.restore()
# ================================================================ 10 gecko
card(ve(7)+1.,num=10,name='TOKAY GECKO',sp='Gekko gecko',credit='Hinrich Kaiser · CC BY 3.0',cx=.5,cy=.22,z=1.0)
def night(c,t,moon=True):
    grad(c,'141B4D','3A4A92');stars(c,t,70);moon and c.drawCircle(655,190,85,pt('FFF1C4'))
    for i in range(9):x=i*250-60;h=220+90*sin(i*2.3);rect(c,x,900-h,210,500,'1B2358');c.drawPath(poly([(x-18,900-h),(x+105,900-h-90),(x+228,900-h)]),pt('151B49'));[rect(c,x+34+76*(j%2),900-h+40+80*(j//2),40,46,'FFD98A' if (i+j)%3 else '2C3777') for j in range(4)]
@shot(v(10)-.2)
def window(c,t,T):
    night(c,t);c.drawPaint(pt('BFE6FF',.10));[c.drawPath(poly([(200+q,1080),(900+q,0),(1010+q,0),(310+q,1080)]),pt('FFFFFF',.05)) for q in(0,520,640)]
    r=sm((T-v(10))/1.75);d=r*2.1+max(0,T-v(12)-.1)*0;y=lerp(1330,470,r);wig=.05*sin(t*2.2);gecko(c,960,y,1.15,-pi/2+wig*.3,d,belly=True,t=t)
    if r>=1:pass
    for i,(a,n) in enumerate(((wd(11,'no glue'),'NO GLUE'),(wd(11,'no suction'),'NO SUCTION CUPS'))):
        k=back((T-a)/.35);x=(360,1560)[i]
        if k>0:
            c.save();c.translate(x,430);c.scale(k,k);c.drawCircle(0,0,180,pt('FFFFFF'))
            if i==0:fill(c,smooth([(-46,-40),(46,-40),(54,110),(-54,110)],50),'FFCD40',9,.2);fill(c,poly([(-30,-44),(30,-44),(9,-112),(-9,-112)]),'FF6A5E',6,.2);text(c,'GLUE',0,60,46,NV);drop(c,0,-128+30*((t*1.2)%1),9,'9FD8FF')
            else:fill(c,smooth([(-112,70),(-70,0),(-20,-30),(-16,-90),(16,-90),(20,-30),(70,0),(112,70),(0,92)],70),'FF6A5E',11,.22)
            c.restore();crossed(c,x,430,130,T-a-.55);label(c,n,x,680,T-a-.2,56)
    question(c,1235,250,240,(T-wd(12,'why'))/.35)
    for q in(0,1):rect(c,q*1860-20,-20,90,1140,'E9DDC8');rect(c,q*1860+(56 if q==0 else -20),-20,14,1140,'CDBDA3')
    rect(c,-20,-20,W+40,62,'E9DDC8');rect(c,-20,1010,W+40,90,'E9DDC8');rect(c,-20,1010,W+40,12,'CDBDA3')
def zoomlay(c,fn,z,a):
    if a<=0:return
    c.saveLayerAlpha(None,int(255*min(1,a)));cam_(c,z,960,540);fn(c);c.restore();c.restore()
@shot(v(13)-.2)
def threezoom(c,t,T):
    c.drawPaint(pt('33406F'));z1,z2=wd(14,'covered'),v(15)+.1
    def toe(c):
        c.drawPaint(pt('4C5E94'));B=smooth([(960,-300),(1240,60),(1300,420),(1190,760),(960,880),(730,760),(620,420),(680,60)],90);fill(c,B,'E8DCC4',30,.16)
        for i in range(12):y=140+i*56;w=250+60*sin((y-60)/760*pi);c.drawPath(poly(spline([(960-w,y-16),(960,y+26),(960+w,y-16)],24),False),ln('C9B596',22));c.drawPath(poly(spline([(960-w,y-22),(960,y+18),(960+w,y-22)],24),False),ln('F7EEDC',7))
        c.drawPath(tube([[960,900],[960,960]],[18,3]),pt('6B5A4B'))
    def hairs(c):
        c.drawPaint(pt('C9B596'));g=np.random.default_rng(3)
        for r in range(9):
            for i in range(34):x=i*62-60+(r%2)*31;y=90+r*150;sw=10*sin(t*2+i*.3+r);c.drawPath(tube(spline([(x,y+90),(x+6,y),(x+26+sw,y-70),(x+58+sw,y-104)],10),np.linspace(11,5,10)),pt(mixc('F7EEDC','D9C4A0',r/9 if i%2 else r/12)))
    def tips(c):
        c.drawPaint(pt('6E7FB8'));limb(c,[(960,1300),(950,900),(930,640)],[120,96,78],'F2E6CE',22)
        for i in range(17):
            a=-pi/2+lerp(-1.25,1.25,i/16);sw=.05*sin(t*2.4+i);p=A_(930,650);m=p+A_(cos(a),sin(a))*250;e=p+A_(cos(a*1.0+sw),sin(a+sw))*lerp(430,520,(i%3)/2);limb(c,[p,m,e],[34,17,10],'F2E6CE' if i%2 else 'E2D2B2',6);c.save();c.translate(*map(float,e));c.rotate(math.degrees(a+sw)+90);fill(c,smooth([(-9,14),(-38,-24),(0,-42),(38,-24),(9,14)],36),'FFF6E2',5,.14);c.restore()
    p1=sm((T-z1)/.9);p2=sm((T-z2)/.9)
    if p1<1:zoomlay(c,toe,lerp(1,7,p1**1.4)+.02*t,1.01)
    if p1>0 and p2<1:zoomlay(c,hairs,lerp(.55,1,p1)*(1+.03*(T-z1))*lerp(1,7,p2**1.4),p1*1.6)
    if p2>0:zoomlay(c,tips,lerp(.5,.96,p2)*(1+.012*(T-z2)),p2*1.6)
    label(c,'TOE',1540,250,T-v(13)-.3 if p1<.4 else -1,84);label(c,'HAIRS',1540,250,T-z1-.7 if p2<.4 else -1,84);label(c,'TIPS',1540,250,T-z2-.8,84);tag(c,'ILLUSTRATION')
def spat(c,x,y,s,h='FFF3DA'):
    limb(c,[(x-40*s,y-900*s),(x-70*s,y-420*s),(x-20*s,y-190*s)],[34*s,30*s,24*s],dk(h,.08),7*s);fill(c,smooth([(x-52*s,y-200*s),(x+22*s,y-206*s),(x+130*s,y-60*s),(x+118*s,y),(x-124*s,y),(x-134*s,y-52*s)],60),h,12*s,.14)
@shot(v(16)-.2)
def touch(c,t,T):
    z=sm((T-v(17)+.3)/2.2);grad(c,'2E3B78','5566A8');gap=lerp(250,16,sm((T-v(16)-.5)/3.4));cam_(c,lerp(.82,1.5,z),lerp(960,960,z),lerp(560,690,z))
    rect(c,-900,760,3800,900,'9FD9EE',.92);rect(c,-900,760,3800,16,'E8FAFF');
    for i in range(-1,6):spat(c,190+i*330,760-gap*(1+.12*sin(i*2.)*(1-z)),1.05+.05*(i%2))
    f=pv(T,wd(16,'very weak'),.6)
    if f>0:
        for i in range(-6,40):
            x=60+i*52+6*sin(t*5+i)
            if gap<60:u=(t*1.4+i*.37)%1;c.drawCircle(x,757-gap*.5-4*sin(t*9+i),5,pt(CY,.9*f))
        for i in range(-1,6):
            for j in(-1,1):x=190+i*330+j*66;arrow(c,(x,830+10*sin(t*4+i)),(x,776+10*sin(t*4+i)),'FF6A5E',f,9)
    c.restore() if False else None
    c.resetMatrix();text(c,'GLASS',250,985,110,'4F9CBD');label(c,'VAN DER WAALS FORCE',960,190,T-wd(17,'van der'),86);tag(c,'ILLUSTRATION')
@shot(v(18)-.2)
def millions(c,t,T):
    a=v(19)-.1;grad(c,'F6E3B8','FFF4D8');rect(c,-20,-20,W+40,190,'8FC6DE');rect(c,-20,160,W+40,16,'5FA9C8')
    if T<a+.2:
        u=max(0,T-v(18)-.75);y=488+1500*u*u;k=1-sm((T-a+.1)/.3);spat(c,960,172,.5) if False else None
        limb(c,[(960,170),(965,260),(960,330 if u<=0 else 280)],[9,7,6],'E2D2B2',2);gecko(c,838,y+4*sin(t*2)*(u<=0),.95,-pi/2,.1+.4*u,t=t);text(c,'1 TIP',1320,330,120,NV)
    else:
        k=sm((T-a-.2)/1.6);n=int(64*k)
        for i in range(64):
            if i<n:x=300+(i%32)*43;l=(150 if i<32 else 110)*back((T-a-.2-1.6*i/64)/.25);c.drawPath(tube(spline([(x,170),(x+8,170+l*.5),(x+26,170+l)],8),np.linspace(8,4,8)),pt('E2D2B2' if i%2 else 'CDB890'))
        y=lerp(1500,468,back((T-a-.1)/.7));sw=.07*sin(t*2.4)*(1-.0);c.save();c.translate(980,300);c.rotate(math.degrees(sw));c.translate(-980,-300);gecko(c,980,y,1.15,-pi/2,.18,t=t);c.restore();n_=int(10**(6.3*sm((T-a-.2)/1.8)));text(c,f'{min(n_,2000000):,}' if n_<1500000 else 'MILLIONS',1530,560,118,NV);text(c,'OF TIPS' if n_>=1500000 else 'TIPS',1530,650,74,'B0762A')
def peeler(c,x,y,s,k,t):
    """side view of a toe: k 0 flat on the wall .. 1 rolled up"""
    at(c,x,y,s);n=40;u=np.linspace(0,1,n);L=900.;b=1-.78*k;cur=np.where(u>b,(u-b)/(1-b+1e-6),0);th=-cur*2.9*k-0*u;dx=np.cos(th)*L/n;dy=np.sin(th)*L/n;P=np.stack([-420+np.cumsum(dx),-40+np.cumsum(dy)],1);T_=nz(np.gradient(P,axis=0));N=np.stack([-T_[:,1],T_[:,0]],1)
    for i in range(2,n,1):
        st=u[i]<b;p=P[i]+N[i]*34;l=26 if st else 34;c.drawPath(tube([p,p+N[i]*l*.6+T_[i]*(-5),p+N[i]*l+T_[i]*(8 if st else -4)],[5,4,2.4]),pt('F7EEDC'))
    limb(c,np.concatenate([[(-900,-330),(-640,-150)],P[::3]]),np.concatenate([[120,84],np.linspace(56,34,len(P[::3]))]),'6F93B8',12,60);[c.drawCircle(float(P[i][0]-N[i][0]*22),float(P[i][1]-N[i][1]*22),9,pt('F08A4B')) for i in range(4,n-3,6)];c.restore()
@shot(v(20)-.2)
def peel(c,t,T):
    grad(c,'F9D9A8','FFF0D2');rect(c,-20,770,W+40,400,'8FC6DE');rect(c,-20,770,W+40,14,'DDF4FB');a=wd(21,'changes');b=wd(21,'peels');k=.12*pv(T,a,.6)+.88*pv(T,b,1.1);cam_(c,1+.03*t*.4,960,600,960,600);lift=max(0,T-b-1.5);peeler(c,900,770-260*sm(lift/.6),1.25,k,t);label(c,'STICK',560,300,T-v(20)-.4 if k<.3 else -1,100);label(c,'PEEL',1330,240,T-b-.1,100,bg=YE)
    if .02<k<.6 or (T>a and k<.9):c.drawPath(poly(spline([(1500,700),(1560,560),(1500,430)],20),False),ln('FF6A5E',14));c.drawPath(poly([(1470,452),(1496,392),(1536,446)]),pt('FF6A5E'))
@shot(v(22)-.2)
def run10(c,t,T):
    c.drawPaint(pt('6A5A8E'));d=t*1.55;off=d*560*1.0
    for r in range(-1,10):
        for q in range(-1,9):y=(r*130+off)%1300-130;row=int((r*130+off)//130)-r*0;x=q*280+(140 if int((y-off)//130)%2 else 0)-60;c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x,y,266,116),8,8),pt(('7E6CA3','766499','8674AB')[(q*7+int((y-off)//130)*3)%3]))
    c.drawPath(ell(1300,240,900,720),pt('FFE6A0',.10));c.drawPath(ell(1300,240,520,420),pt('FFE6A0',.12));gecko(c,900+30*sin(t*1.2),660,1.35,-pi/2+.04*sin(t*5),d*1.25,t=t)
    mx,my=1330+110*sin(t*2.3),250+60*sin(t*3.7);
    for sd in(-1,1):c.drawPath(smooth([(mx,my),(mx+sd*70,my-60*abs(sin(t*28))-14),(mx+sd*84,my+10),(mx+sd*30,my+34)],30),pt('F4E6CE'))
    c.drawPath(ell(mx,my+8,11,30),pt('9A7B5B'))
    for i,s in enumerate(('Stick, peel','peel, stick','stick, peel, many','peel, many')):
        q=wd(22,s);e=T-q
        if 0<e<.62:label(c,('STICK','PEEL')[i%2],(420,1480)[i%2],560,e,110,bg=(('FFFFFF',YE)[i%2]))
# ================================================================ 9 electric eel
card(ve(22)+1.,num=9,name='ELECTRIC EEL',sp='Electrophorus voltai',credit='C. David de Santana et al. · CC BY 4.0',fit=True)
def amazon(c,cam,t,dark=0.):
    sheets(c,cam,t,mixc('A5C48A','4E7A78',dark*.6),mixc('2F6455','16343C',dark*.7));rays(c,t,300,.13,'FFE9A8')
    for i in range(7):
        x=(i*420-cam[0]*.35)%2940-300;h=mixc('4F5A38','26392F',.3*(i%2)+dark*.4);[c.drawPath(tube(spline([(x+j*46,-60),(x+j*70+20*sin(i+j),300),(x+j*120-30,720+60*sin(i*2+j)),(x+j*150,1120)],20),np.linspace(34,12,20)),pt(h)) for j in(-1,0,1)]
    hill(c,cam,.7,960,mixc('75663E','30433A',dark*.6),24,1.);[weed(c,(i*190-cam[0]*.7)%2300-150,1010+(i%3)*22,mixc('6E8A3C','2F4A2C',dark*.5+.2*(i%2)),190+70*(i%3),t,i*1.7,16) for i in range(13)];specks(c,cam,t,60,h='FFE9B0')
@shot(v(25)-.2)
def eel1(c,t,T):
    amazon(c,(t*120,0),t);x=lerp(200,1500,sm(t/5.));eel(c,swim(x,590+30*sin(t*.8),1250,t,40),1.75,t);label(c,'ELECTROPHORUS VOLTAI',960,200,T-wd(25,'Electroph')+.1,74)
@shot(wd(25,'at eight')-.35)
def meter(c,t,T):
    amazon(c,(500+t*30,0),t,.35);eel(c,swim(1040+10*sin(t),835,1200,t,26),1.6,t);k=sm((t-.4)/2.4);V=int(860*k);x,y=1390,480
    fill(c,skia.Path().addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x-330,y-300,660,560),50,50)) or smooth([(x-330,y-300),(x+330,y-300),(x+330,y+260),(x-330,y+260)],80),'FFCD40',16,.18)
    q=smooth([(x-280,y+60),(x-272,y-160),(x-150,y-256),(x+150,y-256),(x+272,y-160),(x+280,y+60)],80);c.drawPath(q,pt('FFF9E8'))
    for i in range(11):a=pi+pi*(.12+.76*i/10);c.drawPath(tube([[x+cos(a)*215,y+40+sin(a)*215],[x+cos(a)*(244 if i%5 else 256),y+40+sin(a)*(244 if i%5 else 256)]],5),pt(NV if i<8 else 'E0453A'))
    a=pi+pi*(.12+.76*(k*.86+.012*sin(t*23)*(k>.98)));c.drawPath(tube([[x,y+40],[x+cos(a)*216,y+40+sin(a)*216]],[9,3]),pt('E0453A'));c.drawCircle(x,y+40,20,pt(NV));text(c,f'{V} VOLTS',x,y+200,118,NV)
    c.drawPath(poly(spline([(x-90,y+262),(x-50,y+370),(1190,900)],24),False),ln('E0453A',9));c.drawCircle(1180,900,17,pt('E0453A'));label(c,'ONE MEASURED EEL',430,240,T-v(26)+.9,60);label(c,'HIGHEST EVER MEASURED',960,985,T-wd(26,'measured')+.4,70,bg=YE)
@shot(v(27)-.2)
def cells(c,t,T):
    a=wd(28,'packed');k=pv(T,a-.2,.8);z=pv(T,wd(28,'work like'),1.);amazon(c,(900+t*20,0),t,.8);cam_(c,1+.45*z,1060,600,960,560);w=(T-a)*.55;eel(c,swim(1500,600,1200,t,22,sp=3),2.1,t,see=k,cells=lambda i,n:max(.12,1-abs((w%1.25)-i/n)*7))
    c.resetMatrix();e=T-wd(28,'batteries')+.5
    if e>0:
        for i in range(9):
            q=back((e-.05*i)/.3)
            if q>0:c.save();c.translate(290+i*168,930);c.scale(q,q);r=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-70,-38,130,76),14,14);c.drawRRect(r,pt('FFE45C' if int(T*9)%9==i else 'C9D0E4'));c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-70,-38,48,76),14,14),pt(NV));rect(c,60,-16,14,32,'8A93AD');text(c,'+',24,20,56,NV);c.restore()
    label(c,'SPECIAL CELLS',960,180,T-a-.3,80);tag(c,'ILLUSTRATION')
def pulse(c,x,y,q,h='FFE45C',R=1500,w=26):
    if 0<q<1:[c.drawPath(ell(x,y,R*q*(1+j*.05),R*q*.62*(1+j*.05)),ln(h if j else 'FFFFFF',w*(1-q)+2,(1-q)*(.9-.3*j))) for j in range(3)]
@shot(v(29)-.2)
def fire(c,t,T):
    a=wd(29,'fire');amazon(c,(1300+t*30,0),t,.6);F_=max(0,1-abs(T-a-.25)/.5) if T<a+.25 else max(0,1-(T-a-.25)/2.2);eel(c,swim(880,640,1100,t,24),1.8,t,see=.75,cells=lambda i,n:max(.12,F_));[pulse(c,700,640,(T-a-.2-.28*j)/2.6) for j in range(3)];hit=T>a+1.9;fish(c,1500+(0 if hit else 40*sin(t)),470+(0 if hit else 26*sin(t*1.7)),3.6,'5FC2B8',t if not hit else a-0*t,0,flip=-1,stripe='2C7F8A')
    if hit:neon(c,poly(spline([(1410,470),(1490,460),(1590,470)],16),False),'FFE45C',.6+.4*sin(t*30))
    F_>.6 and c.drawPaint(pt('FFF6C0',.22*F_))
@shot(v(30)-.2)
def nerves(c,t,T):
    amazon(c,(1800,0),t,.75);s=9.;st=pv(T,wd(31,'stiff')-.2,.25);x,y=960+(3*sin(t*60)*st*max(0,1-(T-wd(31,'stiff'))/.8)),540;fish(c,x,y,s*1.25,'5FC2B8',t*(1) if st<=0 else wd(31,'stiff')-(v(30)-.2)-.2,0,flip=1,stripe=None);c.drawPath(smooth([(x-300,y-50),(x+130,y-100),(x+215,y),(x+130,y+90),(x-300,y+50)],60),pt(NV,.35))
    q=[(x+230,y-40),(x+90,y-20),(x-70,y+6),(x-300,y)];neon(c,poly(spline(q,40),False),'FFE45C',.75+.25*sin(t*20),1.2)
    for i in range(6):
        p=spline(q,40)[6+i*6];[neon(c,poly([tuple(p),(p[0]-46,p[1]+d*74)],False),'FFE45C',.6,.6) for d in(-1,1)];u=(t*1.6+i*.2)%1;k=abs(sin(t*8+i))*(1-st)+st
        for d in(-1,1):fill(c,ell(p[0]-64,p[1]+d*92,54-10*k,17+9*k,d*.3),'FF7B6E',5,.2)
    label(c,'NERVES',1500,250,T-v(30)-.1,80,tail=(-260,210));label(c,'MUSCLES',470,900,T-wd(30,'muscles')+.1,80,tail=(180,-210));label(c,'STIFF!',960,170,T-wd(31,'stiff'),110,bg=YE);tag(c,'ILLUSTRATION')
@shot(v(32)-.2)
def hide(c,t,T):
    amazon(c,(2300+t*12,0),t,.7);tw=[wd(33,'two')+.25*j for j in range(3)];hit=wd(34,'twitches');e=min([9]+[abs(T-q-.1) for q in tw]);k=max(0,1-e/.16);tn=pv(T,wd(34,'exactly'),1.2);hx=lerp(700,900,tn);hy=lerp(720,640,tn);P=swim(hx,hy,1050,t,24,ang=lerp(0,-.12,tn));eel(c,P,1.75,t,see=.55*k,cells=lambda i,n:k)
    for q in tw:pulse(c,600,700,(T-q)/1.3,R=1300,w=16)
    j=max(0,1-abs(T-hit-.15)/.22);fx,fy=1450+22*sin(t*70)*j,600-26*j;fish(c,fx+20,fy,4.3,'5FC2B8',t*.35+j*.3,0,flip=-1,ang=.25*j,stripe='2C7F8A')
    for q in(0,.22,.44):
        z=(T-hit-.15-q)/1.5
        if 0<z<1:c.drawPath(ell(1450,600,520*z,300*z),ln('DFFBFF',10*(1-z)+2,.9*(1-z)))
    c.drawPath(tube(spline([(1580,1120),(1500,900),(1420,700)],14),np.linspace(20,9,14)),pt('3F6B34'));fill(c,smooth([(1270,740),(1330,560),(1480,470),(1640,520),(1660,650),(1540,760),(1400,780)],70),'5E9A48',16,.2,a=.90);c.drawPath(poly(spline([(1300,730),(1470,630),(1630,560)],20),False),ln('3F6B34',7));label(c,'TWITCH!',1470,390,T-hit-.1,84,bg=YE)
@shot(v(35)-.2)
def giveaway(c,t,T):
    amazon(c,(2500,0),t,.85);x=1200;tn=sm(t/3.6);eel(c,swim(lerp(560,760,tn),640,1200,t,18),2.6,t);fish(c,x+260+14*sin(t*50)*(int(t*2.2)%2),560,4.4,'5FC2B8',t*.4,0,flip=-1,stripe='2C7F8A');k=back((T-wd(36,'give'))/.35)
    if k>0:c.save();c.translate(x+250,300);c.scale(k,k);q=poly([(-34,-120),(34,-120),(34,0),(84,0),(0,100),(-84,0),(-34,0)]);neon(c,q,'FF5B9A',.7+.3*sin(t*9));c.drawPath(q,pt('FFD0E2',.4));c.restore();label(c,'HERE!',x+250,120,T-wd(36,'give')-.15,88)
    b=pv(T,ve(36)+.35,.25);b>0 and c.drawPaint(pt('0B1026',b))
