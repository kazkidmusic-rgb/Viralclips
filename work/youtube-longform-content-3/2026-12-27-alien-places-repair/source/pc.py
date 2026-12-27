from kit import *
from pb import DV,DL,GOLD
import s1
# ================================================================ 3 DEADVLEI
OR,OD='E8743B','A9442A';CLY='F1E8DA';BK='33262B'
def clay(c,y=760,off=0,k=1.,col=CLY):
    rect(c,-20,y,W+40,H,col);g=np.random.default_rng(3)
    if k>0:
        for j in range(9):
            Y=y+8+j*j*4.6;s=60+j*32
            for i in range(-1,int(W/s)+3):
                x=(i+.5*(j%2))*s-(off*(.4+.07*j))%s;Yn=y+8+(j+1)**2*4.6;c.drawPath(poly([(x+g.uniform(-6,6),Y),(x+s*.5,Y+(Yn-Y)*.3),(x+s*.95,Y)],False),ln('CDBDA8',1.2+.35*j,k));c.drawPath(poly([(x+s*.5,Y+(Yn-Y)*.3),(x+s*.5+g.uniform(-5,5),Yn)],False),ln('CDBDA8',1.2+.35*j,k))
def dead(c,cam,t,S=None,k=1.,h=OR,d=OD,col=CLY):
    sky(c,S or DV);o=cam[0];dunes(c,[(-500+i*1100,790,1500,330+60*(i%2)) for i in range(4)],mixc(h,'F2A06A',.25),mixc(d,'C8623A',.25),off=o*.12);dunes(c,[(-900+i*1600,800,2000,420-120*(i%2)) for i in range(4)],h,d,off=o*.25);clay(c,770,o,k,col)
TR=[(260,820,300,2),(760,800,240,5),(1250,835,350,9),(1720,805,250,13),(2250,840,360,21),(2800,815,290,33),(3300,835,340,4)]
def trees(c,cam,t,T=TR,h=BK,**k):
    for x,y,s,q in T:
        X=x-cam[0]*.8
        if -300<X<W+300:sh(c,X,y,s*.35);bare(c,X,y,s,h,q,**k)
def d_pal(c,t,cam,s):
    dead(c,(300,0),t);trees(c,(300,0),t);drift(c,t,'F2C79A',40,480,740,1050,a=.6);q=[sm((t-.2-i*.85)/.95) for i in range(4)];c.saveLayer(None,None);c.drawPaint(pt('FFF8E8'));cl=skia.Paint(BlendMode=skia.BlendMode.kClear,AntiAlias=True)
    for i in range(4):
        if q[i]>0:u=np.linspace(-100,-100+2150*q[i],30);c.drawPath(tube(np.stack([u,140+i*265+24*np.sin(u*.006+i)],1),150),cl)
    c.restore()
    for i,h in enumerate(('2F7FD0',OR,CLY,BK)):
        k=back((t-1.1-i*.85)/.35)
        if k>0:c.drawCircle(1700,340+i*180,74*k,pt('FFFFFF'));c.drawCircle(1700,340+i*180,62*k,pt(h))
        if 0<q[i]<1:x=-100+2150*q[i];y=140+i*265;c.drawPath(tube([[x,y],[x+190,y-190]],[20,14]),pt('8A5A32'));c.drawPath(ell(x-10,y+6,34,86,.8),pt(('2F7FD0',OR,'CDBDA8',BK)[i]))
def d_river(c,t,cam,s):
    """seen from above and a little from the side: the river shifts away, sand closes in, trees lose their leaves"""
    k=sm((t-2.)/3.6);lf=1-sm((t-2.6)/3.);sky(c,DV);gr=mixc('9DB56A',CLY,k);dunes(c,[(-600+i*1200,560,1600,220) for i in range(3)],OR,OD);rect(c,0,540,W,H,gr)
    if k>.3:c.save();c.saveLayerAlpha(None,int(255*sm((k-.3)/.6)));clay(c,545,0,1.,CLY);c.restore();c.restore()
    y=lambda q:760+110*sin(q*.0042)-420*k*0;w=66*(1-k)+1
    if w>3:u=np.linspace(-60,W+60,40);P_=np.stack([u,700+90*np.sin(u*.0045)],1);c.drawPath(tube(P_,w+16),pt(mixc('C9B88A',CLY,k)));c.drawPath(tube(P_,w),pt('3E9CCB'));[c.drawPath(ell((i*260+t*150)%2100-60,700+90*sin(((i*260+t*150)%2100-60)*.0045),44*w/66,4),pt('CFEFF8',.9)) for i in range(8)]
    for x,yy,s_,q in((230,660,200,2),(640,900,300,5),(1080,850,280,9),(1500,940,330,13),(1790,640,190,21)):sh(c,x,yy,s_*.35);bare(c,x,yy,s_,mixc('6B4A3A',BK,k),q,leaf=lf,lc='5E9E4E',sway=sin(t*1.3)*1.5*lf)
    g=np.random.default_rng(3)
    if .05<k<1:
        for i in range(60):t0=2.4+g.uniform(0,2.6);a=t-t0;x,yy=g.uniform(120,1800),g.uniform(500,800);[c.drawPath(ell(x+60*a+20*sin(a*5+i),yy+130*a,9,5,a*3+i),pt('B98A3A' if i%2 else '8FA04A',min(1,max(0,2-a)))) for _ in(0,) if 0<a<2]
    dunes(c,[(-1700+1500*k,1130,1500,430),(W+500-1300*k,1140,1700,380)],OR,OD);drift(c,t,'F2C79A',46,520,560,1060,a=.75*sm((t-3)/1.));label(c,'RIVER',480,560,(t-.8) if t<3.4 else -1,80,tail=(80,150));label(c,'RIVER SHIFTS, SAND MOVES IN',960,150,t-3.6,84)
def d_green(c,t,cam,s):
    sky(c,WU_);dunes(c,[(-600+i*1200,700,1600,260) for i in range(3)],OR,OD);rect(c,0,680,W,H,'9DB56A');c.drawPath(tube([[-60,960],[600,900],[1300,950],[2000,890]],[80,70,80,90],40),pt('3E9CCB'));[c.drawPath(ell((i*260+t*170)%2100-60,925+16*sin(i*2),60,5),pt('CFEFF8',.9)) for i in range(9)]
    for x,yy,s_,q in((300,800,330,2),(860,780,280,5),(1330,800,360,9),(1760,780,300,13)):sh(c,x,yy,s_*.35);bare(c,x,yy,s_,'6B4A3A',q,leaf=back((t-.2-x/4000)/.7),lc='5E9E4E',sway=sin(t*1.5+x)*1.4)
WU_=[(0,'5FB3DC'),(170,'8CCAE2'),(330,'BADDDF'),(470,'DCEAD8'),(590,'F0F0D8')]
def d_time(c,t,cam,s):
    """days race past; the shadows of the trees turn like the hands of a clock"""
    P_=2.5;u=(t/P_)%1;a=lerp(-1,1,u);dk_=sm((abs(a)-.72)/.28);NGT=[(0,'0E1440'),(170,'171E56'),(330,'262C6C'),(470,'3E3A80'),(590,'6A4F90')];sky(c,lerpsky(DV,NGT,dk_))
    if dk_>.2:stars(c,t,110,5)
    c.drawCircle(960+a*1050,640-460*cos(a*1.45),70,pt('FFE9A8'));m=lambda h:mixc(h,'1B1A5E',.5*dk_);dunes(c,[(-900,800,2000,420),(700,800,2000,330)],m(OR),m(OD));clay(c,770,0,1.,m(CLY))
    for x,y,s_,q in((330,850,300,2),(960,900,430,9),(1600,850,320,13)):
        L=-a*2.6;c.save();c.translate(x,y);M_=skia.Matrix();M_.setAll(1,-L*.0-0,0,0,1,0,0,0,1);c.concat(skia.Matrix.MakeAll(1,-L,0,0,-.42,0,0,0,1));c.saveLayerAlpha(None,int(90*(1-dk_)));bare(c,0,0,s_,'4A3B66',q);c.restore();c.restore();bare(c,x,y,s_,m(BK),q)
def d_morph(c,t,cam,s):
    k=sm((t-2.2)/2.6);dead(c,(0,0),t,lerpsky(DV,SO,k),1-k,mixc(OR,'C9A27A',k),mixc(OD,'A8805E',k),mixc(CLY,'D9BE94',k))
    if k<.98:c.save();c.saveLayerAlpha(None,int(255*(1-sm((k-.55)/.35))));bare(c,960,900,560*(1-.15*k),BK,9);c.restore();c.restore()
    q=back((t-3.5)/1.2)
    if q>0:c.save();c.saveLayerAlpha(None,int(255*sm((t-3.4)/.5)));dragon(c,960,900,1.25,q,1.5*sin(t*1.4));c.restore();c.restore()
    drift(c,t,'FFFFFF',34,460,760,1060,a=.6*(1-k));g=np.random.default_rng(4);[c.drawPath(ell(960+cos(i*2.4)*(60+260*a_),560+sin(i*2.4)*(40+230*a_),9,5,i+t*3),pt('6CC07A',1-a_)) for i in range(26) for a_ in(((t-3.4-g.uniform(0,.5))/1.3),) if 0<a_<1]
def deadv():
    F=dict(dst='FFFFFF')
    return[(card(3),Cd(3,'DEADVLEI','NAMIBIA')),
    (468.6,Q(lambda c,t,cam,s:(dead(c,cam,t),trees(c,cam,t)),dict(x=1150,g=flat(868),s=.42,w=(0,800,-1,6)),z=zin(1.3,1.,5),cy=700)),
    (473.6,Q(lambda c,t,cam,s:(dead(c,cam,t),trees(c,cam,t)),dict(x=380,w=(0,1300,-1,8),g=flat(970),s=1.15,pose=P(head=(0.,(1.5,.8,-.16),(4.6,.8,0.)),bl=(1.,3.4,5.6))),cam=lambda t:(170*t,0),**F)),
    (480.4,Q(d_pal)),(485.35,Q(d_green)),(488.65,Q(d_river)),
    (495.75,Q(lambda c,t,cam,s:(dead(c,(600,0),t),sh(c,1180,985,260),bare(c,1180,985,900,BK,5)),dict(x=520,w=(0,330,-.6,1.),g=flat(1020),s=1.75,pose=P(arm=(None,(.9,.1,(30,-60)),(1.,.5,(98,-104))),head=-.10,gaze=(1,-.4),bl=(1.9,)),wind=(-30,75)),z=zin(1.,1.05,3))),
    (498.9,Q(d_time)),
    (506.4,Q(lambda c,t,cam,s:(sky(c,DV),clay(c,820,0,1.),trees(c,(200,0),t,[(500,860,120,2),(700,880,150,5),(980,870,130,9),(1500,875,150,13),(1800,860,120,21)]),dunes(c,[(-700,1120,2300,560)],OR,OD),dunes(c,[(1100,1150,1500,200)],OR,OD)),dict(x=470,w=(0,300,-.8,2.2),g=lambda x:float(np.interp(x,[-700,-240,266,680,2000],[1120,997,717,560,1100])),s=.6,pose=P(bl=(2.8,)),wind=(-130,20)),z=zin(1.12,1.,5),cy=600,sh=False,dst='F2A06A')),
    (511.7,Q(d_morph))]
# ================================================================ 2 SOCOTRA
SO=[(0,'6FBBDD'),(170,'9CD0E2'),(330,'C6E2DE'),(470,'E6E8D0'),(590,'F8E6BE')]
def soc(c,cam,t,S=None,T=True,sil=None):
    m=(lambda h:h) if sil is None else (lambda h:mixc(h,'2A1840',sil));sky(c,S or SO);clouds(c,t,cam=cam[0],a=.9 if sil is None else .5)
    band_hill(c,cam,.10,640,m('A9A7A6'),80,1.,.0019,shade=10);band_hill(c,cam,.22,740,m('B99B7C'),66,2.4,.0024,[(-40,18,m('A5866A')),(20,16,m('CDB194'))],shade=10)
    if T:[dragon(c,120+i*430-cam[0]*.3,800+16*sin(i*2),.36+.05*(i%3),1,sin(t+i),m('A08772'),m('4E9F68')) for i in range(9)]
    band_hill(c,cam,.45,860,m('C9A27A'),34,.4,.0027,[(-10,16,m('B48C66'))],shade=10)
def rocks(c,cam,g,h='D3AE84',seed=6):
    ground(c,cam,g,h,peb=False);r=np.random.default_rng(seed)
    for i in range(26):
        X=r.uniform(-300,3800);s=r.uniform(14,46);d=r.uniform(20,150);x=X-cam[0]
        if -90<x<W+90:fill(c,smooth([(x-s*1.4,g(X)-cam[1]+d),(x-s*.8,g(X)-cam[1]+d-s*.8),(x+s*.3,g(X)-cam[1]+d-s),(x+s*1.3,g(X)-cam[1]+d-s*.2),(x+s,g(X)-cam[1]+d+s*.2)],30),mixc(h,'8A7A76',r.uniform(.2,.6)),s*.24,.26)
ARB=[(32.6,30),(35,28.1),(37.2,24.6),(39.1,21.3),(41.2,18.5),(42.8,15.),(43.4,12.7),(45.2,12.9),(48.7,14.),(52.2,15.7),(55.2,17.6),(57.8,19.),(59.8,22.4),(56.6,24.4),(56.3,26.2),(54,24.2),(51.5,24.3),(50.2,26.5),(48,30),(48,34),(32,34)]
AFR=[(28,31),(32.4,30),(33.6,27.7),(35.5,24),(37.3,21),(38.5,18),(40,15),(42.8,12.6),(43.3,11.4),(45,10.5),(48,11.2),(51.2,11.8),(51,10.4),(49.5,7.),(47.8,4.2),(45,1.9),(42.5,-1),(28,-1)]
def s_map(c,t,cam,s):
    z=lerp(1.,1.9,sm((t-1.4)/2.4));c.save();c.translate(960,540);c.scale(z,z);X,Y=lambda lo:(lo-46)*46,lambda la:-(la-17)*48;fx_,fy=X(53.8),Y(12.5);k=sm((t-1.4)/2.4);c.translate(-lerp(0,fx_-90,k),-lerp(0,fy-40,k))
    c.drawPaint(pt('5FB9D8'));[c.drawPath(ell((i*283)%2300-1100+16*sin(t+i),(i*197)%1300-600,46,4),pt('A9E0EE',.7)) for i in range(40)]
    for L,h in((AFR,'E8C78E'),(ARB,'F0D49C')):q=poly([(X(a),Y(b)) for a,b in L]);q2=skia.Path(q);q2.offset(8,10);c.drawPath(q2,pt('3E93B4'));c.drawPath(q,pt(h));c.drawPath(q,ln('FFFFFF',4))
    text(c,'YEMEN',X(47.5),Y(15.4),58,'8A6A4A');text(c,'SOMALIA',X(46.6),Y(7.6),44,'8A6A4A');text(c,'INDIAN OCEAN',X(57),Y(7.5),46,'E6F7FB')
    for lo,la,w,h_ in((53.85,12.5,32,11),(53.1,12.12,7,4),(52.3,12.2,9,5),(53.3,12.1,5,3)):c.drawPath(ell(X(lo),Y(la),w,h_),pt('F0D49C'));c.drawPath(ell(X(lo),Y(la),w,h_),ln('FFFFFF',3))
    u=(t-1.7)/.3
    if u>0:y=fy-(1-min(1,u)**2)*400;c.drawPath(smooth([(fx_,y),(fx_-26,y-42),(fx_-18,y-74),(fx_,y-82),(fx_+18,y-74),(fx_+26,y-42)],50),pt('FF4B3E'));c.drawCircle(fx_,y-52,11,pt('FFFFFF'))
    b=X(62)-t*46;by=Y(10.2)+4*sin(t*3);c.drawPath(smooth([(b-44,by),(b+44,by),(b+28,by+22),(b-30,by+22)],30),pt('8A5A32'));c.drawPath(poly([(b-2,by-4),(b-2,by-74),(b-46,by-12)]),pt('FFFFFF'));c.drawPath(poly([(b+4,by-4),(b+4,by-60),(b+36,by-10)]),pt('FFE3B8'));label(c,'SOCOTRA',fx_+150,fy-60,t-2.1,50);c.restore()
def s_close(c,t,cam,s):
    soc(c,(300,0),t);rocks(c,(0,0),flat(930));dragon(c,1240,960,1.5,back((t-.4)/.9),1.2*sin(t*1.3))
def bottle(c,x,y,s,t,k=1.):
    """desert rose: swollen trunk, pink flowers"""
    c.save();c.translate(x,y);c.scale(s*k,s*k);fill(c,smooth([(-90,10),(-104,-70),(-70,-150),(-34,-220),(30,-226),(66,-150),(98,-70),(88,10)],70),'C9A791',16,.25);T=[(-120,-330),(-60,-360),(0,-380),(64,-352),(118,-310),(-24,-318),(36,-322)]
    for a,b in T:c.drawPath(tube([[0,-200],[a*.5,-262],[a,b]],[22,13,7],14),pt('B8947E'))
    for i,(a,b) in enumerate(T):
        for q in range(5):an=q*2*pi/5+i+.1*sin(t*2+i);c.drawPath(ell(a+cos(an)*17,b+sin(an)*17,14,9,an),pt('F0709C'))
        c.drawCircle(a,b,8,pt('FFE3EE'));c.drawPath(ell(a-26,b+16,17,7,.6),pt('4E9F68'));c.drawPath(ell(a+26,b+16,17,7,-.6),pt('4E9F68'))
    c.restore()
def gecko(c,x,y,s,t):
    c.save();c.translate(x,y);c.scale(s,s);u=np.linspace(0,1,22);S_=np.stack([150-330*u,20*np.sin(u*6-t*4)*(.2+u)],1);r=np.interp(u,[0,.08,.2,.3,.5,.62,1],[14,26,17,24,25,14,2])
    for i,(a,sd) in enumerate(((5,-1),(5,1),(12,-1),(12,1))):p=S_[a];q=p+[10*sin(t*8+i*2)+(14 if a==5 else -14),sd*58];c.drawPath(tube([p,(p+q)/2+[(-8),0],q],[9,7,6],10),pt('B77E4C'));[c.drawPath(tube([q,q+[cos(z)*15,sin(z)*15]],[4,5]),pt('B77E4C')) for z in(sd*pi/2-.8,sd*pi/2,sd*pi/2+.8)]
    fill(c,tube(S_,r,44),'D59A5E',6,.2,extra=lambda c:[c.drawCircle(*map(float,S_[j]+[0,(-8 if j%2 else 8)]),7,pt('9A6338')) for j in range(3,20)]);[c.drawCircle(138,d*15,5,pt('17152E')) for d in(-1,1)];c.restore()
def bird(c,x,y,s,t):
    c.save();c.translate(x,y);c.scale(s,s);c.translate(0,-abs(sin(t*3))*8);[c.drawPath(tube([[a,60],[a+4,110]],4),pt('5A4A4A')) for a in(-8,22)];c.drawPath(smooth([(-70,10),(-190,60),(-180,84),(-50,56)],30),pt('262A44'));fill(c,smooth([(-90,30),(-60,-26),(0,-56),(60,-46),(84,0),(50,54),(-20,72),(-70,60)],70),'34395E',12,.3);fill(c,ell(76,-62,44,38),'34395E',8,.25);c.drawPath(poly([(112,-74),(168,-58),(112,-46)]),pt('2A1C22'));c.drawCircle(90,-70,8,pt('FFFFFF'));c.drawCircle(92,-70,5,pt('17152E'));f=.5+.5*sin(t*3);c.drawPath(smooth([(-70,0),(-10,-34),(46,-4),(-10,30),(-110,36+20*f)],40),pt('C9743A'));c.restore()
def s_cards(c,t,cam,s):
    c.drawPaint(pt('2F7F8C'));[c.drawPath(ell(960,540,w,w*.6),pt('3E95A0',.35)) for w in(1100,800,500)]
    def pan(i,x,h,f):
        k=back((t-.2-i*.9)/.45)
        if k<=0:return
        c.save();c.translate(x,500);c.scale(k,k);c.rotate((-3,1.5,3)[i]+.8*sin(t*1.4+i));c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-262,-332,540,690),40,40),pt('14404A',.4));c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-270,-345,540,690),40,40),pt('FFFFFF'));q=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-248,-323,496,540),28,28);c.drawRRect(q,pt(h));c.save();c.clipRRect(q);f();c.restore();text(c,('DRAGON BLOOD TREE','SOCOTRA STARLING','GECKOS')[i],0,300,58,NV);c.restore()
    pan(0,360,'BFE3E6',lambda:(rect(c,-300,150,600,200,'D3AE84'),dragon(c,0,170,.55,1,1.5*sin(t*1.4))));pan(1,960,'FBE3B4',lambda:(c.drawPath(tube([[-300,110],[0,96],[300,120]],[13,15,10]),pt('8A6A4A')),bird(c,-10,-10,1.15,t)));pan(2,1560,'F3C9A8',lambda:(c.save(),c.rotate(-38),gecko(c,0,-40,1.15,t),c.restore()));label(c,'FOUND NOWHERE ELSE',960,980,t-3.2,100)
def s_resin(c,t,cam,s):
    c.drawPaint(pt('BFA184'));g=np.random.default_rng(4)
    for i in range(16):X=-60+i*134;c.drawPath(tube([[X,-20],[X+g.uniform(-30,30),360],[X+g.uniform(-30,30),720],[X,1120]],[10,20,14,18],30),pt('A48468' if i%2 else 'CDB294'))
    c.drawPath(smooth([(900,360),(1100,330),(1140,360),(930,410)],40),pt('6B3A34'));L=min(1,t/3.4);P_=spline([(1010,372),(1016,500),(990,640),(1004,790)],50);n=max(3,int(50*L));q=P_[:n];c.drawPath(tube(q+[-6,8],np.linspace(20,30,n)),pt('6B1420',.4));c.drawPath(tube(q,np.linspace(18,27,n)),pt('C41E32'));e=q[-1];c.drawPath(smooth([e+[-27,-10],e+[-34,28],e+[0,56],e+[34,28],e+[27,-10]],40),pt('C41E32'));c.drawPath(tube(q+[-8,0],np.linspace(3,5,n)),pt('FF8A8A',.8));c.drawPath(ell(float(e[0])-12,float(e[1])+18,7,13),pt('FFC4C4'))
    a=(t-3.3)
    if a>0:y=e[1]+50+700*a*a;c.drawPath(smooth([(1004,y-40),(980,y),(1004,y+26),(1028,y)],30),pt('C41E32'))
    label(c,'RED RESIN',1430,560,t-1.4,120,tail=(-360,-40))
def s_drag(c,t,cam,s):
    """a storybook: neon dragon curls up and becomes the tree"""
    c.drawPaint(pt('1B1440'));stars(c,t,90,6);[c.drawPath(ell(960,1050,w,w*.16),pt('2A2060',.7)) for w in(1100,800)];k=sm((t-3.4)/1.5)
    if k<1:
        u=np.linspace(0,1,40);x=960+620*(1-k)*np.cos(u*5.2+t*1.2-1)*(1-.35*u);y=lerp(440,620,k)+230*(1-k)*np.sin(u*7.4+t*1.9)*(.5+.5*u)+80*np.sin(u*3);S_=np.stack([x,y],1);r=np.interp(u,[0,.06,.14,.5,1],[26,44,30,34,3]);q=tube(S_,r*(1-.5*k),80);a=1-sm((k-.4)/.5)
        for wd,al in((50,.10),(28,.18),(12,.5)):c.drawPath(q,ln('FF3F5E',wd,al*a))
        for d,h_ in((-1,'8E1F3A'),(1,'B8283F')):
            b=S_[11];fl=(.55+.75*sin(t*6))*(1-.6*k);tip=lambda A,R_:b+R_*(1-k)*np.array([cos(A),sin(A)]);A0=-pi/2+d*.28;w_=[tip(A0-.5*d+(.55-fl)*.5,300),tip(A0+.05*d+(.55-fl)*.6,250),tip(A0+.5*d+(.55-fl)*.7,190)];c.drawPath(poly(np.concatenate([spline([b,(b+w_[0])/2+[0,-26],w_[0]],12),spline([w_[0],(w_[0]+w_[1])/2*.8+b*.2,w_[1]],8),spline([w_[1],(w_[1]+w_[2])/2*.8+b*.2,w_[2]],8)])),pt(h_,a));[c.drawPath(tube([b,e_],[7,2]),pt('FF9A5A',a)) for e_ in w_]
        c.drawPath(q,pt('D92C46',a));N_=nz(np.gradient(S_,axis=0));P_=np.stack([-N_[:,1],N_[:,0]],1)
        for i in range(4,36,2):c.drawPath(poly([S_[i]-N_[i]*12+P_[i]*r[i]*.8,S_[i]+N_[i]*12+P_[i]*r[i]*.8,S_[i]+P_[i]*(r[i]+26)]),pt('FF9A5A',a))
        h=S_[1];v=-N_[1];p=P_[1];c.drawPath(smooth([h+p*34,h+v*30+p*30,h+v*92+p*14,h+v*92-p*14,h+v*30-p*30,h-p*34],40),pt('D92C46',a));[c.drawPath(tube([h+p*d*20,h-v*50+p*d*52],[9,2]),pt('FFD9A0',a)) for d in(-1,1)];[c.drawCircle(*map(float,h+v*26+p*d*17),8,pt('FFE27A',a)) for d in(-1,1)]
        f=max(0,sin(t*2.4))
        if f>.3 and k<.05:
            for i in range(14):z=((t*2.2+i/14)%1);e=h+v*(110+260*z)+p*(sin(i*3.)*70*z);c.drawCircle(*map(float,e),10+34*z*f,pt('FFB03A' if i%2 else 'FF6A2B',(1-z)*.8))
    j=back((t-3.9)/.9)
    if j>0:
        c.save();c.saveLayerAlpha(None,int(255*sm((t-3.9)/.5)));dragon(c,960,1000,1.45,j,sin(t*1.4),'8E3A44','C93A50');c.restore();c.restore()
def goat(c,x,y,s,t,h='F4EBDD',ph=0,walk_=True):
    c.save();c.translate(x,y);c.scale(s,s);q=sin(t*7+ph)*(1 if walk_ else 0)
    for i,(a,sg) in enumerate(((-44,1),(-34,-1),(34,-1),(44,1))):c.drawPath(tube([[a,-60],[a+q*sg*16,-4]],[8,5]),pt(dk(h,.25) if i in(1,2) else h));c.drawCircle(a+q*sg*16,-3,6,pt('4A3A3A'))
    fill(c,smooth([(-66,-70),(-50,-108),(10,-112),(56,-104),(64,-74),(30,-54),(-40,-54)],60),h,9,.2);b=6*sin(t*2+ph);c.drawPath(tube([[50,-94],[74,-126+b]],[20,14]),pt(h));fill(c,smooth([(62,-140+b),(84,-150+b),(120,-122+b),(112,-108+b),(76,-110+b)],40),h,5,.2);c.drawPath(tube([[74,-146+b],[62,-180+b],[40,-190+b]],[6,5,2],10),pt('7A6A5A'));c.drawCircle(90,-132+b,4,pt('17152E'));c.drawPath(tube([[-64,-96],[-80,-112+8*sin(t*8)]],[6,3]),pt(h));c.restore()
def house(c,x,y,s):
    fill(c,poly([(x-150*s,y),(x-146*s,y-150*s),(x+146*s,y-150*s),(x+150*s,y)]),'D9BC96',14*s,.2,extra=lambda c:[c.drawPath(ell(x-130*s+(i%8)*38*s+(i//8%2)*18*s,y-16*s-(i//8)*32*s,17*s,13*s),pt(('C7A680','E6CDAA')[i%2])) for i in range(40)]);rect(c,x-160*s,y-166*s,320*s,20*s,'A9835E');rect(c,x-26*s,y-92*s,54*s,92*s,'4A6E7E');rect(c,x+72*s,y-104*s,36*s,36*s,'4A6E7E')
class Vil:
    def __init__(s,D):
        s.m=Man(-140,walk(0,760,-.4,3.8),flat(960),.95,pose=P(arm=(None,(3.9,.1,(20,-60)),(4.,.4,(50,-190)),(4.5,.3,(74,-180)),(4.8,.3,(46,-188)),(5.1,.3,(74,-180))),bl=(1.,4.4),smile=1.)).run(D)
        s.p=[person(1240,dict(jac='4E8FA8',jac2='3B748C',tro='E8E0D0',hair='2B1D2E',band='F4EBDD',skin='B87A52'),.95,-1,P(arm=(None,(4.3,.1,(20,-60)),(4.4,.4,(48,-188)),(4.9,.3,(72,-178)),(5.2,.3,(46,-188))),bl=(1.6,3.),smile=1.),D),person(1440,dict(jac='E8A23E',jac2='C98430',tro='7A4E6E',hair='3A241C',band='F4EBDD',skin='B87A52'),.62,-1,P(bl=(2.,4.),smile=1.,head=-.12),D,seed=8)]
    def draw(s,c,t,i):
        c.save();cam_(c,1.02+.008*t,960,560);soc(c,(700,0),t);house(c,1620,900,1.25);house(c,1290,870,.8);rocks(c,(0,0),flat(900));dragon(c,420,920,.95,1,1.2*sin(t*1.3));[goat(c,x+(20 if q%2 else 12)*t,y,z,t,h,q*2) for q,(x,y,z,h) in enumerate(((700,925,.8,'F4EBDD'),(860,940,.9,'8A6A52'),(560,945,.85,'E3D2BC')))]
        for m in s.p+[s.m]:f=m.F[i];sh(c,m.wx(f['X']),m.g(0)+5,78*m.s);man.draw(c,f,m)
        c.restore()
def s_grow(c,t,cam,s):
    e=sm(t/4.6);d=(t*1.1)%1;soc(c,(900,0),t,lerpsky(SO,GOLD,.5+.5*sin(t*6)),True);rocks(c,(0,0),flat(930));sh(c,1180,940,300*e);dragon(c,1180,950,lerp(.12,1.45,e),lerp(.15,1,sm((t-1.2)/3.)),1.2*sin(t*1.6))
def s_mir(c,t,cam,s):
    k=sm((t-2.3)/1.8);S_=[(0,'3E9FE0'),(130,'62B6EA'),(260,'8ACBF0'),(380,'B4E0F5'),(480,'DDF2F7')];c.save();c.translate(960,540);c.rotate(180*k);c.translate(-960,-540);mirror(c,t,S_,1.)
    c.save();c.clipRect(skia.Rect.MakeLTRB(-300,-300,W+300,540));dragon(c,960,560,1.,1,sin(t*1.4));c.restore();c.save();c.translate(0,1080);c.scale(1,-1);c.saveLayerAlpha(None,170);c.clipRect(skia.Rect.MakeLTRB(-300,-300,W+300,540));dragon(c,960,560,1.,1,sin(t*1.4));c.restore();c.restore();c.restore()
def soco():
    return[(card(2),Cd(2,'SOCOTRA','YEMEN')),(525.5,Q(s_map)),
    (531.7,Q(s_close,dict(x=640,g=flat(985),s=1.3,w=(0,260,-.5,1.3),pose=P(head=(0.,(1.1,.6,-.3)),gaze=(1,-.9),bl=(2.6,))),z=zin(1.06,1.,4))),
    (535.85,Q(lambda c,t,cam,s:(soc(c,cam,t,SUNS_,True,.62),c.drawCircle(1250-cam[0]*.03,560,100,pt('FFE9A8')),[dragon(c,x-cam[0]*.75,940,z,1,sin(t+i),'2A1840','2A1840') for i,(x,z) in enumerate(((500,1.),(1250,1.25),(2050,1.05)))],ground(c,cam,flat(930),'2A1840',peb=False),[neon(c,ell(x-cam[0]*.75,940-330*z,520*z,190*z),'FF7AB8',0,1) for x,z in()]),dict(x=330,w=(0,1100,-1,8.4),g=flat(960),s=.9),cam=lambda t:(120*t,0),sh=False)),
    (543.15,Q(lambda c,t,cam,s:(soc(c,(1500,0),t),rocks(c,(300,0),flat(930)),[bottle(c,x,y,z,t,back((t-.2-i*.3)/.5)) for i,(x,y,z) in enumerate(((330,930,.9),(1500,950,1.35),(1010,915,.7)))]),dict(x=640,g=flat(1000),s=1.,pose=P(crouch=(0.,(.9,.6,.8)),lean=(.05,(.9,.6,.5)),bl=(2.,),arm=(None,(1.,.1,(30,-20)),(1.1,.5,(92,-60))))))),
    (547.05,Q(s_cards)),(554.2,Q(s_resin)),(559.05,Q(s_drag)),(566.2,Vil),
    (573.1,Q(s_grow,dict(x=420,g=flat(990),s=1.2,pose=P(head=(0.,(1.,2.5,-.32)),gaze=(1,-.7),bl=(1.5,3.6),arm=(None,(3.4,.1,(20,-60)),(3.5,.5,(60,-160)))))),),
    (579.55,Q(s_mir))]
SUNS_=[(0,'5B4B8E'),(170,'94589A'),(330,'D86F7C'),(470,'F59B63'),(590,'FFCB73')]
# ================================================================ 1 UYUNI
UY=[(0,'2E8FD8'),(130,'54AAE4'),(260,'7FC2EE'),(380,'ACDAF4'),(480,'DCF0F8')]
def salt(c,hor,off=(0,0),a=1.,h='FBFCFF',ed='C3D3E6',wet=0.):
    """hexagon crust in perspective"""
    c.save();c.clipRect(skia.Rect.MakeLTRB(-400,hor,W+400,H+400));rect(c,-400,hor,W+800,H,h);F=lambda X,Z:(960+X*620/Z,hor+330/Z)
    for j in range(-1,26):
        for i in range(-24,25):
            r=.42;X0=i*r*1.732+(j%2)*r*.866-(off[0]%(r*1.732));Z0=.55+j*r*1.5-(off[1]%(r*3));
            if Z0<.42:continue
            x,y=F(X0,Z0)
            if not -300<x<W+300:continue
            P_=[F(X0+r*cos(pi/6+q*pi/3)*(1+.06*sin(i*3+q)),max(.3,Z0+r*sin(pi/6+q*pi/3))) for q in range(4)];c.drawPath(poly(P_,False),ln(ed,max(.7,7/Z0),a*min(1,2.6/Z0)))
            if Z0<2.4:c.drawPath(poly([(p[0],p[1]-3/Z0) for p in P_],False),ln('FFFFFF',max(.5,3/Z0),a))
    c.restore()
def uy_sky(c,t,S=UY,hor=540,mt=1.):s1.halfsky(c,t,S,mt,hor=540)
def dry(c,t,off=(0,0),S=UY):uy_sky(c,t,S);salt(c,538,off)
def y_big(c,t,cam,s):dry(c,t,(0,t*.25));
def y_bigf(c,t,cam,s):
    k=back((t-1.6)/.4)
    if k>0:c.save();c.translate(960,250);c.scale(k,k);c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-650,-165,1300,310),50,50),pt(NV,.94));text(c,'LARGEST SALT FLAT',0,0,170,'FFFFFF');text(c,'IN THE WORLD',0,108,96,YE);c.restore()
def y_wet(c,t,cam,s):
    k=sm((t-1.)/3.2);r=sm(t/.6)*(1-sm((t-3.4)/.8));S_=lerpsky(UY,STORM,.55*r);dry(c,t,S=S_)
    if k>0:c.save();c.saveLayerAlpha(None,int(255*k));c.clipRect(skia.Rect.MakeLTRB(-300,540,W+300,H+300));mirror(c,t,S_,1.);c.restore();c.restore()
    if r>0:
        g=np.random.default_rng(3)
        for i in range(40):u=(t*1.6+g.uniform())%1;y=570+g.uniform()**.7*500;z=(y-540)/300;c.drawPath(ell(g.uniform(0,W),y,(10+70*u)*z,(3+16*u)*z),ln('FFFFFF',3*(1-u)+.4,(1-u)*r))
    rain(c,t,r,gy=760)
def real_in(c,t):
    """the real flooded salt flat, whole photo, slides in next to the drawing"""
    if t<=0:return
    if not hasattr(real_in,'im'):real_in.im=skia.Image.open('photos/01b-uyuni-mirror.jpg')
    from s1 import Card
    e=back(t/.5);w,h=824,618;c.save();c.translate(492-(1-e)*1100,520);c.rotate(-1.6-(1-e)*9+.35*sin(t*1.1));z=1+.012*t;c.scale(z,z)
    c.drawRect(skia.Rect.MakeXYWH(-w/2-10,-h/2-6,w+48,h+88),pt(NV,.28));c.drawRect(skia.Rect.MakeXYWH(-w/2-24,-h/2-24,w+48,h+88),pt('FFFFFF'))
    c.drawImageRect(real_in.im,skia.Rect.MakeXYWH(-w/2,-h/2,w,h),skia.SamplingOptions(skia.CubicResampler.Mitchell()));text(c,'REAL PHOTO',-w/2,h/2+46,38,NV,al='l');Card.credit(None,c,'Photo: sconstantine · CC BY-SA 3.0',w/2,h/2+45);c.restore()
class Van:
    def __init__(s,D):s.m=Man(640,walk(0,800,-1,D+.5),flat(660),.8,pose=P(bl=(1.6,4.)),wind=(-60,40)).run(D)
    def draw(s,c,t,i):
        k=1-sm((t-1.2)/2.6);c.save();cam_(c,1.18-.018*t,960,540);mirror(c,t+8,SUN,k,k,'FFD9C7',('5B3FA0',.10*k+.02),'7A5FB0');c.drawCircle(1500,410,64,pt('FFF1C4'));c.drawCircle(1500,670,64,pt('FFF1C4',.9));f=s.m.F[i];c.save();c.translate(0,1320);c.scale(1,-1);c.saveLayerAlpha(None,190);man.draw(c,f,s.m);c.restore();c.restore();rings(c,s.m,t,660);c.restore();real_in(c,t-3.1);c.save();cam_(c,1.18-.018*t,960,540);man.draw(c,f,s.m);c.restore()
def y_basin(c,t,cam,s):
    k=sm((t-1.4)/3.6);uy_sky(c,t,UY);rect(c,-20,538,W+40,H,'C7B4AE');[c.drawPath(poly(spline([(-20,600+i*70),(600,585+i*70),(1300,612+i*70),(1960,596+i*70)],40),False),ln('B9A49E',12)) for i in range(4)];x=np.arange(-20,W+40,20.);b=np.where(abs(x-960)<600,860,860-460*sm_v((abs(x-960)-600)/330));Pp=poly(np.concatenate([np.stack([x,b],1),[[W+40,H],[-20,H]]]));L=lerp(600,846,k);c.save();c.clipRect(skia.Rect.MakeLTRB(120,L,1800,H));rect(c,0,L,W,400,mixc('3E9CCB','BFE0E8',k*.6));rect(c,0,L,W,7,'E2F6FB');c.restore()
    if k<.97:[c.drawCircle((i*211)%1240+340+10*sin(t+i),L+20+((i*67)%int(max(12,846-L))),6,pt('FFFFFF')) for i in range(34)];[c.drawPath(tube([[420+i*220+16*sin(t*3+i),L-30-((t*.5+i*.3)%1)*220],[420+i*220+16*sin(t*3+i+1),L-80-((t*.5+i*.3)%1)*220]],[5,2]),pt('FFFFFF',.8*(1-((t*.5+i*.3)%1)))) for i in range(6)]
    c.drawPath(Pp,pt('9A7F78'));y2=b-6-52*k*(abs(x-960)<640);c.drawPath(poly(np.concatenate([np.stack([x[abs(x-960)<640],y2[abs(x-960)<640]],1),np.stack([x[abs(x-960)<640],b[abs(x-960)<640]+6],1)[::-1]])),pt('FFFFFF'));c.drawPath(Pp,pt('9A7F78',0));[c.drawPath(poly(np.stack([x,b+60+i*56],1),False),ln('7F6662',12)) for i in range(4)]
    label(c,'NO WAY OUT',330,250,(t-.4) if t<3.2 else -1,84,tail=(60,170));label(c,'WATER EVAPORATES',960,440,(t-1.6) if t<4.4 else -1,84);label(c,'SALT STAYS',960,700,t-4.,110,tail=(0,110))
def sm_v(x):x=np.clip(x,0,1);return x*x*(3-2*x)
def satel(c,x,y,s,t,ang=0):
    c.save();c.translate(x,y);c.rotate(ang);c.scale(s,s)
    for d in(-1,1):rect(c,d*46-(0 if d>0 else 0),-6,d*50,12,'C9D2E6');c.save();c.translate(d*190,0);rect(c,-98,-52,196,104,'2B4FA8');[rect(c,-98+i*49,-52,4,104,'8FB4F0') for i in range(5)];rect(c,-98,-3,196,5,'8FB4F0');c.restore()
    fill(c,skia.Path().addRoundRect(skia.Rect.MakeXYWH(-50,-64,100,128),14,14),'F7B733',12,.25);rect(c,-50,-14,100,14,'FFFFFF');c.drawPath(poly([(-22,64),(22,64),(36,96),(-36,96)]),pt('C9D2E6'));c.drawCircle(0,-92,22,pt('E8EDF6'));c.drawPath(tube([[0,-92],[0,-64]],4),pt('C9D2E6'));c.drawCircle(38,-46,7,pt('FF4B3E' if int(t*3)%2 else '7A2A2A'));c.restore()
def y_sat(c,t,cam,s):
    c.drawPaint(pt('0D1235'));stars(c,t,140,7);c.drawPath(ell(960,2150,2300,1400),pt('35A0E0',.25));c.drawPath(ell(960,2170,2260,1380),pt('B98A6E'));g=np.random.default_rng(4)
    for i in range(16):c.drawPath(ell(g.uniform(0,W),g.uniform(840,1080),g.uniform(70,190),g.uniform(8,22)),pt('A07458' if i%2 else 'CBA083'))
    c.drawPath(smooth([(520,900),(760,850),(1080,846),(1390,884),(1430,940),(1160,990),(800,996),(560,956)],70),pt('FFFFFF'));x=lerp(420,960,sm(t/7.6));y=300+24*sin(t*.8);w=150
    k=sm((t-1.4)/.6)
    if k>0:c.drawPath(poly([(x-12,y+80),(x+12,y+80),(x+w,930),(x-w,930)]),pt(CY,.16*k));neon(c,poly([(x-12,y+80),(x-w,930)],False),CY,k*.7,.5);neon(c,poly([(x+12,y+80),(x+w,930)],False),CY,k*.7,.5);neon(c,ell(x,930,w,34),CY,k,.6);[neon(c,poly([(x-w*((t*.8+i/3)%1),lerp(y+80,930,(t*.8+i/3)%1)),(x+w*((t*.8+i/3)%1),lerp(y+80,930,(t*.8+i/3)%1))],False),CY,k*.4,.4) for i in range(3)]
    satel(c,x,y,1.15,t,-6+4*sin(t*.8));k=back((t-3.6)/.4)
    if k>0:
        c.save();c.translate(1600,420);c.scale(k,k);c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-250,-170,500,300),30,30),pt('101A44'));c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-250,-170,500,300),30,30),ln(CY,5));text(c,'CALIBRATING',0,-100,62,'FFFFFF');u=np.linspace(-200,200,60);e=1-sm((t-4.2)/2.2);c.drawPath(poly(np.stack([u,20+60*e*np.sin(u*.05+t*5)+14*e*np.sin(u*.2)],1),False),ln('7BE8F5',8));c.drawPath(poly([(-200,20),(200,20)],False),ln('FF7AB8',4,.8))
        if t>6.3:text(c,'OK',0,110,70,'8FF0A0')
        c.restore()
def y_wave(c,t,cam,s):
    dry(c,t,(t*.0,0));x=lerp(200,1700,t/9);satel(c,x,150+20*sin(t),.34,t,-10)
def y_win(c,t,cam,s):
    mirror(c,t,DAY);k=back((t-.3)/.4);c.save();c.translate(1250,330);c.scale(k,k);[neon(c,ell(0,0,230+20*sin(t*4),230+20*sin(t*4)),YE,.8) for _ in(0,)];fill(c,ell(0,0,215),YE,16,.18);text(c,'1',0,120,340,NV);c.restore();g=np.random.default_rng(3)
    for i in range(90):a=t-.4-g.uniform(0,.4);x=g.uniform(0,W);[c.drawPath(ell(x+30*sin(a*4+i),-40+a*g.uniform(260,520),11,6,a*5+i),pt((YE,CY,'FF5B9A','FFFFFF','6CCB6B')[i%5])) for _ in(0,) if a>0]
NGH=[(0,'0B1038'),(130,'141A50'),(260,'262A6C'),(380,'473C88'),(480,'7A5298')]
class Sea:
    """one spot, changing weather: dry, storm, mirror, starry night"""
    def __init__(s,D):s.m=Man(620,walk(0,620,4.2,8.4),flat(690),1.05,pose=P(bl=(1.,3.,6.),head=(0.,(4.4,.6,-.05),(8.2,.6,-.25)),gaze=(1,-.2)),wind=(-60,45)).run(D)
    def draw(s,c,t,i):
        w=sm((t-1.6)/.7)*(1-sm((t-3.4)/.8));wet=sm((t-2.2)/1.6);n=sm((t-6.)/1.6);S_=lerpsky(lerpsky(UY,STORM,.7*w),NGH,n);dry(c,t,S=S_);cl=mixc('FFFFFF','5A5A9E',n)
        if wet>0:c.save();c.saveLayerAlpha(None,int(255*wet));mirror(c,t,S_,1.,1.,cl,('1E3FA0',.12),mixc('5E7FC0','2A2A66',n));c.restore();c.restore()
        if n>0:
            c.saveLayerAlpha(None,int(255*n));g=np.random.default_rng(9)
            for q in range(260):
                u=g.uniform();b=q<150;x=u*W if b else g.uniform(0,W);y=(470-430*u+g.normal(0,34) if b else g.uniform(0,500));r=g.uniform(1,3.4);h=('FFFFFF','BFE6FF','FFD0F0')[q%3];z=.6+.4*sin(t*4+q)
                if y<510:c.drawCircle(x,y,r,pt(h,z));c.drawCircle(x,1080-y,r,pt(h,z*.8))
            for a,wd in((.07,150),(.09,90),(.10,46)):[c.drawPath(tube([[0,sg(470)],[960,sg(270)],[1920,sg(40)]],wd,30),pt('C9A0F0',a)) for sg in((lambda v:v),(lambda v:1080-v))]
            c.restore()
        f=s.m.F[i]
        if wet>.1:c.save();c.translate(0,1380);c.scale(1,-1);c.saveLayerAlpha(None,int(170*wet));man.draw(c,f,s.m);c.restore();c.restore();rings(c,s.m,t,690)
        else:sh(c,s.m.wx(f['X']),694,80)
        man.draw(c,f,s.m);rain(c,t,w,gy=760)
class Grid:
    """all ten places as pages: which one is yours?"""
    def __init__(s,D):
        import pa,pb;s.im=[];L=[lambda c:bisti(c,(200,0),1) or [hoodoo(c,x,960,h,w,k) for x,h,w,k in((960,640,380,3),(1500,420,260,5),(420,460,250,8))],lambda c:(pa.rum(c,(0,0),1),pa.arch(c,960,1000,.9),pa.sand(c,(0,0),flat(950))),lambda c:(pa.land_(c,(300,0),1),pa.lava(c,(0,0),flat(930))),lambda c:pa.cotton(c,1),lambda c:pb.spring(c,1),lambda c:(pb.lenc(c,(200,0),1),),lambda c:pb.wuling(c,(400,0),1),lambda c:(dead(c,(0,0),1),trees(c,(0,0),1)),lambda c:(soc(c,(0,0),1,T=False),rocks(c,(0,0),flat(930)),dragon(c,960,980,1.6)),lambda c:mirror(c,1,DAY)]
        for f in L:sf=skia.Surface(W,H);q=sf.getCanvas();f(q);s.im.append(sf.makeImageSnapshot())
    def draw(s,c,t,i):
        c.drawPaint(pt(YE));[c.drawPath(poly([(j*190+t*26,-20),(j*190+80+t*26,-20),(j*190-420+t*26,1100),(j*190-500+t*26,1100)]),pt('F9BE28')) for j in range(-3,16)]
        for q,im in enumerate(s.im):
            k=back((t-.08*q)/.35)
            if k<=0:continue
            hv=max(0,1-abs(t-1.2-.17*q)/.22);x=210+(q%5)*375;y=370+(q//5)*340;c.save();c.translate(x,y);c.scale(k*(1+.10*hv),k*(1+.10*hv));c.rotate((-2,1.5)[q%2]);rect(c,-160,-108,336,232,NV,.25);rect(c,-170,-118,340,236,'FFFFFF');c.drawImageRect(im,skia.Rect.MakeXYWH(-160,-108,320,180),skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear));c.drawCircle(-150,-100,38,pt(NV));text(c,str(10-q),-150,-82,52,YE);text(c,('BISTI','WADI RUM','LANDMANNALAUGAR','PAMUKKALE','GRAND PRISMATIC','LENÇÓIS','WULINGYUAN','DEADVLEI','SOCOTRA','UYUNI')[q],0,107,34,NV);c.restore()
        text(c,'YOUR NUMBER ONE?',960,160,140,NV,sm(t/.4))
def y_end(c,t,cam,s):
    c.drawPaint(pt(NV));stars(c,t,120,8);k=back(t/.5);c.save();c.translate(700,430);c.scale(k*(1+.02*sin(t*2)),k*(1+.02*sin(t*2)));logo(c,0,0,1.35,t);c.restore()
    for j,(x,y,w,s_,h) in enumerate(((1440,330,470,'YOUR #1?','FFFFFF'),(1530,560,400,'COMMENT!',CY))):
        q=back((t-.8-j*.6)/.35)
        if q>0:c.save();c.translate(x,y);c.scale(q,q);c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w/2,-80,w,150),60,60),pt(h));c.drawPath(poly([(-w*.3,60),(-w*.1,60),(-w*.36,118)]),pt(h));text(c,s_,0,32,96,NV);c.restore()
    c.drawPath(ell(1000,1160,1500,230),pt('22306E'))
def uyu():
    A=dict(cam=lambda t:(0.,0.))
    return[(card(1),Cd(1,'SALAR DE UYUNI','BOLIVIA')),
    (589.95,Q(y_big,dict(x=960,g=flat(700),s=.42,w=(0,300,-.5,6)),y_bigf)),
    (594.75,Q(lambda c,t,cam,s:dry(c,t,(.24*t,0)),dict(x=420,w=(0,1130,-1,7),g=flat(930),s=1.35),cam=lambda t:(190*t,0),dst='FFFFFF')),
    (600.3,Q(y_wet,dict(x=700,g=flat(720),s=.95,pose=P(head=(0.,(.4,.4,-.25),(3.6,.6,.12)),gaze=(1,.2),bl=(1.6,3.4),arm=(None,(.4,.1,(20,-60)),(.5,.4,(56,-186)),(3.4,.6,(30,-60)))))),),
    (606.1,Van),(612.85,Q(y_basin)),(618.65,Q(y_sat)),
    (626.55,Q(y_wave,dict(x=800,g=flat(985),s=1.55,pose=P(arm=(None,(.8,.1,(20,-60)),(.9,.4,(46,-196)),*[(1.4+i*.35,.3,(74 if i%2==0 else 40,-190)) for i in range(16)]),head=(0.,(.5,.5,-.3)),gaze=(1,-.9),bl=(1.5,4.,6.2),smile=1.)))),
    (634.4,Q(y_win,dict(x=620,g=flat(700),s=1.15,pose=lambda t:dict(jump=max(0,sin((t-.5)*5.2))*70*(.5<t<2.9),arm=(50,-168),arm2=(-46,-160),smile=1.,head=-.12,blink=bl(t,2.4))),refl=700,sh=False)),
    (637.85,Sea),(647.4,Grid),
    (650.65,Q(y_end,dict(x=1060,g=flat(985),s=1.15,pose=P(arm=(None,(1.,.1,(20,-60)),(1.1,.4,(46,-196)),*[(1.6+i*.35,.3,(74 if i%2==0 else 40,-190)) for i in range(20)]),bl=(.8,3.,5.4,8.),smile=1.)),sh=False))]
SH=deadv()+soco()+uyu()
