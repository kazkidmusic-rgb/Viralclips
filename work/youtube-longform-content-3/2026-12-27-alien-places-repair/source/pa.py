from kit import *
# ================================================================ 9 WADI RUM
WS=[(0,'5FB3DC'),(170,'8CCAE2'),(330,'BADDDF'),(470,'E8E2C6'),(590,'FBDDA8')]
MARS=[(0,'B8683F'),(170,'CC8050'),(330,'DD9A64'),(470,'EBB37C'),(590,'F6CD9A')]
SUNS=[(0,'5B4B8E'),(170,'94589A'),(330,'D86F7C'),(470,'F59B63'),(590,'FFCB73')]
RS='D9743F'
def mesa(c,x,y,w,h,col,seed=1,k=1.):
    g=np.random.default_rng(seed);n=9;top=[(x-w/2+w*(i+.5)/n,y-h*g.uniform(.84,1.05)*(1 if 0<i<n-1 else .8)) for i in range(n)];Pp=smooth([(x-w*.56,y+40),(x-w*.52,y-h*.42)]+top+[(x+w*.52,y-h*.42),(x+w*.57,y+40)],140)
    def ex(c):
        for i in range(5):Y=y-h*(.16+.18*i);c.drawPath(tube([[x-w*.6,Y],[x-w*.2,Y+9],[x+w*.2,Y-6],[x+w*.6,Y+4]],[h*.018]*4,20),pt(dk(col,.10) if i%2 else lt(col,.14)))
        for i in range(n+2):X=x-w*.5+w*i/(n+1)+g.uniform(-14,14);c.drawPath(tube([[X,y-h*g.uniform(.75,1.)],[X+g.uniform(-14,14),y-h*.4],[X+g.uniform(-20,20),y+30]],[2,w*.012,w*.022],12),pt(dk(col,.24)))
        c.drawPath(smooth([(x+w*.18,y-h*1.2),(x+w*.7,y-h*1.2),(x+w*.7,y+60),(x+w*.3,y+60),(x+w*.12,y-h*.5)],50),pt('4A1F4A',.20))
    fill(c,Pp,col,16,.22,extra=ex)
def rum(c,cam,t,S=WS,m=0.,near=True,cl=True):
    sky(c,S)
    if cl:clouds(c,t,cam=cam[0],a=.9)
    k=lambda h:mixc(h,'8E3B22',m*.4)
    for x,w,h,s in((-100,700,250,3),(620,560,190,4),(1250,760,280,5),(2050,700,240,6),(2800,800,260,9)):mesa(c,x-cam[0]*.12,735-cam[1]*.12,w,h,k('C98A86'),s)
    for x,w,h,s in((160,620,460,13),(1660,700,540,15),(2700,600,420,17)):mesa(c,x-cam[0]*.3,830-cam[1]*.3,w,h,k('C2613E'),s)
    band_hill(c,cam,.45,850,k('DE8450'),24,1.4,.0024,shade=8)
def arch(c,x,y,s,col='C65A33',e=1.,hole=True):
    """natural arch: e = how far the opening has been worn"""
    q=smooth([(x-760*s,y+60),(x-700*s,y-330*s),(x-560*s,y-600*s),(x-180*s,y-720*s),(x+260*s,y-700*s),(x+590*s,y-560*s),(x+720*s,y-300*s),(x+780*s,y+60)],140);ho=smooth([(x-430*s*e,y+80),(x-420*s*e,y-250*s*e),(x-210*s*e,y-470*s*e),(x+110*s*e,y-480*s*e),(x+360*s*e,y-300*s*e),(x+420*s*e,y+80)],110);c.save()
    if e>.02:c.clipPath(ho,skia.ClipOp.kDifference,True)
    def ex(c):
        g=np.random.default_rng(5)
        for i in range(7):Y=y-(60+100*i)*s;c.drawPath(tube([[x-900*s,Y],[x-300*s,Y-14*s],[x+300*s,Y+16*s],[x+900*s,Y]],[17*s]*4,24),pt(dk(col,.12) if i%2 else lt(col,.13)))
        for i in range(9):X=x+(-700+170*i)*s;c.drawPath(tube([[X,y-g.uniform(420,660)*s],[X+20*s,y-200*s],[X-16*s,y+60]],[2,8*s,14*s],12),pt(dk(col,.24)))
    fill(c,q,col,26*s,.24,extra=ex);c.restore()
    if e>.02:c.save();c.clipPath(q,skia.ClipOp.kIntersect,True);q2=skia.Path(ho);c.clipPath(ho,skia.ClipOp.kDifference,True);c.drawPath(q2,ln(dk(col,.42),46*s));c.restore()
sand=lambda c,cam,g,m=0.,seed=3:ground(c,cam,g,mixc('E89A5C','D2663A',m),seed=seed)
def glyph(c,k,x,y,s,h,t=0,w=9):
    """rock carvings: camel, person, archer, goat"""
    L=lambda *p,r=1.:c.drawPath(poly([(x+a*s,y+b*s) for a,b in p],False),ln(h,w*s*r));q=.18*sin(t*6)
    if k=='camel':L((-60,0),(-40,-8),(-20,-34),(-4,-46),(12,-34),(30,-8),(46,-4),(62,-12),(78,-52),(98,-52));[L((a,0),(a+q*(30 if i%2 else -30),62)) for i,a in enumerate((-52,-36,34,50))];L((-60,0),(-76,26))
    if k=='man':c.drawCircle(x,y-62*s,13*s,pt(h));L((0,-48),(0,6),(-18+q*30,60));L((0,6),(18-q*30,60));L((-28,-10),(0,-36),(28,-12))
    if k=='archer':c.drawCircle(x,y-62*s,13*s,pt(h));L((0,-48),(0,6),(-22,60));L((0,6),(20,60));L((0,-34),(44,-34));L((36,-72),(54,-34),(36,4));L((20,-34),(84,-34),r=.6)
    if k=='goat':L((-40,0),(34,0),(52,-24));L((52,-24),(66,-22));L((48,-26),(30,-58),(4,-62));[L((a,0),(a+q*(20 if i%2 else -20),44)) for i,a in enumerate((-36,-24,20,32))]
def wall(c,x=0,col='C4623B'):
    c.drawPaint(pt(col));g=np.random.default_rng(3)
    for i in range(9):Y=60+i*130;c.drawPath(tube([[-200-x,Y],[600-x,Y+24*sin(i)],[1500-x,Y-20],[2900-x,Y+10]],[16+10*(i%3)]*4,30),pt(dk(col,.09) if i%2 else lt(col,.10)))
    for i in range(9):X=g.uniform(-100,2700)-x;Y=g.uniform(0,900);c.drawPath(tube([[X,Y],[X+g.uniform(-30,30),Y+130],[X+g.uniform(-40,40),Y+280]],[1,7,1],14),pt(dk(col,.25)))
GL=[('camel',620,330,1.5),('man',820,330,1.35),('camel',1040,340,1.5),('archer',1290,560,1.5),('goat',1530,590,1.4),('goat',1690,540,1.2),('man',640,600,1.4),('camel',900,610,1.7),('goat',1400,330,1.2),('man',1230,320,1.2)]
def w_wall(c,t,cam,s):
    c.save();c.translate(-cam[0]*.0,0);wall(c)
    for i,(k,x,y,z) in enumerate(GL):
        q=sm((t-.5-i*.42)/.5)
        if q>0:glyph(c,k,x+4,y+5,z,'F3B98A',0,9*q);glyph(c,k,x,y,z,'7E2F22',0,9*q)
    c.restore();ground(c,(0,0),flat(960),'E0905A')
def w_live(c,t,cam,s):
    wall(c,t*30,'A84F35');c.drawPaint(pt('2A1238',.45))
    for i,(k,x,y,z) in enumerate((('man',-200,560,2.2),('camel',60,560,2.4),('camel',420,560,2.4),('camel',780,560,2.4),('man',1080,560,2.2))):
        X=x+t*150;b=abs(sin(t*6+i))*10
        for w,a,h in((26,.18,'FF9A4B'),(12,.6,'FFB468'),(5,1,'FFF0D8')):glyph(c,k,X,y-b,z,mixc('70302B',h,a),t+i,w)
    for i,(k,x,y,z) in enumerate((('goat',300,880,1.6),('goat',560,900,1.5),('archer',30,890,1.7))):
        X=x+t*(210 if k=='goat' else 190);glyph(c,k,X,y-abs(sin(t*8+i))*14,z,'F7C08A',t*1.4+i,8)
def w_len(c,t,cam,s):
    rum(c,cam,t);sand(c,cam,flat(930));x=lerp(300,1500,sm((t-1.3)/3.9));y=560+40*sin(t*1.4)
    def f(c):c.save();c.translate(x,y);c.scale(1.5,1.5);c.translate(-x,-y);wall(c,0,'B95A38');[glyph(c,k,a,b+30,z*.8,'5F2320',t,9) for k,a,b,z in GL+[('camel',330,520,1.4),('man',480,520,1.3),('goat',220,640,1.2)]];c.restore()
    lens(c,x,y,250,f,back((t-.9)/.4),handle=True)
def w_arch(c,t,cam,s):
    e=sm((t-3.2)/7.5);r=sm((t-.6)/.6)*(1-sm((t-10.6)/.8));S=lerpsky(WS,STORM,r*.8);sky(c,S);clouds(c,t,60,110,mixc('FFFFFF','6E8296',r),1,7,4,s0=200)
    for x,w,h,q in((160,620,300,13),(1700,700,340,15)):mesa(c,x,850,w,h,'C98A76',q)
    band_hill(c,(0,0),.45,870,'DE8450',20,1.4,.0024);arch(c,960,960,1.02,e=e);sand(c,(0,0),flat(930));g=np.random.default_rng(3)
    if .8<t<10.8:
        for q in range(30):
            a=(t*1.1+g.uniform())%1;an=g.uniform(pi,2*pi);x=960+cos(an)*430*e;y=930+sin(an)*470*e;c.drawCircle(x+10*a,min(925,y+560*a*a),g.uniform(4,11),pt('F0A66C',min(1,3*(1-a))*(1 if e>.03 else 0)))
        for q in range(6):a=(t*.5+q*.19)%1;x=-300+a*2600;y=330+q*105;c.drawPath(poly(spline([(x-260,y),(x-90,y-14),(x+60,y+10),(x+200,y-6)],24),False),ln('FFFFFF',6,.5*sin(pi*a)*max(r,.3)))
    rain(c,t,r,960,740,240,gy=930);label(c,'WIND',330,190,(t-1.6) if t<9.5 else -1,72);label(c,'RAIN',330,290,(t-2.3) if t<9.5 else -1,72)
def helmet(c,h1,h2):pass
def w_mars(c,t,cam,s):
    k=sm((t-.5)/1.2)*(1-sm((t-5.2)/.5));rum(c,cam,t,lerpsky(WS,MARS,k),k,cl=k<.5)
    if k>0:c.drawCircle(1450,190,46*k,pt('F9E3C3'));c.drawCircle(1610,280,24*k,pt('F3D3AC'))
    sand(c,cam,flat(930),k)
def w_marsf(c,t,cam,s):
    m=s.m;f=m.F[min(int(round(t*FPS)),len(m.F)-1)];k=back((t-1.0)/.35)*(1-sm((t-5.2)/.25))
    if k>0:
        x=m.wx(f['X']+f['nk'][0]+4)-cam[0];y=f['nk'][1]*m.s-42*m.s;q=ell(x,y,92*m.s*k);c.drawPath(q,pt('BDF3FA',.20));neon(c,q,CY,1,.7);c.drawPath(poly(spline([(x+30,y-62),(x+58,y-36),(x+66,y-4)],10),False),ln('FFFFFF',9,.8))
    burst(c,900,430,t-5.3,YE)
def wadi():
    T=[card(9)]
    return[(T[0],Cd(9,'WADI RUM','JORDAN')),
    (91.95,Q(lambda c,t,cam,s:(rum(c,cam,t),sand(c,cam,flat(935))),dict(x=300,w=(0,1500,-1,9),g=flat(935),s=.6),cam=lambda t:(150*t,0),dst='F3BE8D')),
    (98.4,Q(lambda c,t,cam,s:(rum(c,(500,0),t),arch(c,960,960,1.28),sand(c,(500,0),flat(945))),dict(x=430,w=(0,1700,-.5,7),g=flat(945),s=.42),z=lambda t:lerp(1.35,1.,sm(t/5)),cy=700,dst='F3BE8D')),
    (104.05,Q(w_mars,dict(x=420,w=(0,1100,-1,8),g=flat(930),s=1.25,pose=P(bl=(.6,3.),head=(-.02,(1.5,.6,-.16),(5.2,.4,0.)),gaze=(1,-.4))),w_marsf,cam=lambda t:(150*t,0),dst='F3BE8D')),
    (110.2,Q(w_wall,dict(x=80,w=(0,280,-.6,1.8),g=flat(1010),s=1.3,pose=P(bl=(2.5,5.),arm=(None,(1.7,.1,(20,-40)),(1.8,.7,(92,-128)),(4.,1.,(84,-150))),head=-.05,gaze=(1,-.4),smile=.9)),z=zin(1.,1.08,7),cy=560)),
    (116.5,Q(w_live)),
    (123.6,Q(w_len,dict(x=1700,g=flat(1010),s=.9,f=-1,pose=P(bl=(1.,3.6),head=(0.,(1.5,1.,-.12)),arm=(None,(1.2,.1,(30,-60)),(1.3,.5,(56,-150)))))),),
    (129.9,Q(w_arch)),
    (142.1,Q(lambda c,t,cam,s:(rum(c,cam,t,SUNS,.5),c.drawCircle(1380,560,90,pt('FFE9A8')),mesa(c,560,1050,1150,420,'9C3F33',21),arch(c,1500,1010,.5,'A8472F'),sand(c,cam,flat(980),.7)),dict(x=430,g=flat(652),s=.62,pose=P(arm=(20,-100),head=-.06,bl=(1.5,)),wind=(-140,20)),z=lambda t:1.25-.05*t,cy=600,sh=False)),
    (145.6,Q(lambda c,t,cam,s:(rum(c,cam,t,lerpsky(SUNS,LS,sm((t-1.6)/3)),.5*(1-sm((t-1.6)/3)),cl=False),lmount(c,1100-cam[0]*.4,870,1500,620,sm((t-1.8)/3.4),4),sand(c,cam,flat(935),.4)),dict(x=240,w=(0,1250,-1,9),g=flat(935),s=1.05),cam=lambda t:(130*t,0),dst='F3BE8D'))]
# ================================================================ 8 LANDMANNALAUGAR
LS=[(0,'7FB4CC'),(170,'9CC7D4'),(330,'BCD8D9'),(470,'DAE5DC'),(590,'F1EEDD')]
LC_=['E9C9A4','C98C6B','8FA67E','E4B87E','7F8FA0','D9A48C','B9C49A','A8705E']
def lmount(c,x,y,w,h,k=1.,seed=1,cols=LC_,a=1.):
    """rhyolite mountain: soft diagonal bands of colour; k paints them in"""
    g=np.random.default_rng(seed);Pp=smooth([(x-w*.55,y+80),(x-w*.42,y-h*.20),(x-w*.22,y-h*.62),(x-w*.05,y-h*.98),(x+w*.09,y-h*.90),(x+w*.24,y-h*.55),(x+w*.42,y-h*.24),(x+w*.56,y+80)],120)
    def ex(c):
        for i in range(8):
            q=sm(k*8-i)
            if q<=0:continue
            X0=x-w*.62+i*w*.15;Pq=[(X0+w*.20,y-h*1.05),(X0+w*.12+16*sin(i),y-h*.7),(X0+w*.13,y-h*.35),(X0-w*.02,y+90)];n=30;S_=spline(Pq,n)[:max(2,int(n*q))];c.drawPath(tube(S_,np.linspace(w*.045,w*.085,n)[:len(S_)]),pt(cols[(i+seed)%len(cols)]))
        for i in range(6):X=x-w*.4+i*w*.16;c.drawPath(tube([[X+w*.05,y-h*.55],[X+w*.02,y-h*.2],[X-w*.03,y+70]],[1,7,13],12),pt('4A3B66',.16))
        c.drawPath(smooth([(x+w*.02,y-h*1.1),(x+w*.7,y-h*1.1),(x+w*.7,y+100),(x+w*.26,y+100),(x+w*.10,y-h*.4)],50),pt('3B3166',.18))
    fill(c,Pp,mixc('E8DCC6',cols[seed%len(cols)],.25),14,.16,a,extra=ex)
    for u,v in((-.12,.80),(.16,.66),(-.27,.45)):c.drawPath(smooth([(x+w*u-40,y-h*v),(x+w*u+20,y-h*v-26),(x+w*u+80,y-h*v+4),(x+w*u+20,y-h*v+18)],30),pt('FFFFFF',.9*k))
def land_(c,cam,t,k=1.,S=LS,moss=True):
    sky(c,S);clouds(c,t,cam=cam[0],a=.9)
    for i,(x,w,h) in enumerate(((100,1000,300),(980,1200,360),(1900,1100,310),(2800,1200,340))):lmount(c,x-cam[0]*.14,760-cam[1]*.14,w,h,k,i+2,[mixc(q,'BFD4DA',.35) for q in LC_])
    for i,(x,w,h) in enumerate(((-60,1100,470),(1560,1300,560),(3000,1200,500))):lmount(c,x-cam[0]*.32,880-cam[1]*.3,w,h,k,i+5)
    if moss:band_hill(c,cam,.5,890,'8FA860',22,.7,.0024,shade=8)
def lava(c,cam,g,h='3A3548',seed=4,x0=-1e9,x1=1e9):
    ground(c,cam,g,h,peb=False);r=np.random.default_rng(seed)
    for i in range(46):
        X=r.uniform(-500,4600);s=r.uniform(16,52);d=r.uniform(-4,170);xx=X-cam[0]
        if -90<xx<W+90 and x0<X<x1:q=smooth([(xx-s*1.3,g(X)-cam[1]+d+10),(xx-s*.8,g(X)-cam[1]+d-s*.7),(xx-s*.1,g(X)-cam[1]+d-s*(1.05)),(xx+s*.7,g(X)-cam[1]+d-s*.55),(xx+s*1.3,g(X)-cam[1]+d+10)],14);fill(c,q,mixc(h,'5B5470',r.uniform(0,.5)),s*.22,.3)
def shard(c,x,y,s,t,k=1.):
    """obsidian: facets that catch the light as it turns"""
    n=9;a=np.linspace(0,2*pi,n,endpoint=False)+t*.5;R=np.array([1,.8,1.15,.85,1.05,.75,1.2,.9,.82]);X=np.cos(a)*R;V=[(-.34,-250),(-.02,-205),(.0,-60),(.0,60),(0,190)];G=[.42,.88,1.12,1.0,.55]
    rg=[[np.array([x+(X[i]*165*g_+18*sin(k_*2.))*s,y+(yy+26*sin(i*2.1+k_)*(1 if k_ else .5)+30*sin(a[i])*g_)*s]) for i in range(n)] for k_,((_,yy),g_) in enumerate(zip(V,G))]
    for k_ in range(4):
        for i in range(n):
            j=(i+1)%n;am=(a[i]+a[j]+(2*pi if j==0 else 0))/2
            if sin(am)<-.12:continue
            l=max(0,cos(am-2.2+.5*sin(i*3+k_*2)))**6;h=mixc('17152B','6C6A9C',.10+.75*l);c.drawPath(poly([rg[k_][i],rg[k_][j],rg[k_+1][j],rg[k_+1][i]]),pt(dk(h,.10*k_)));c.drawPath(poly([rg[k_][i],rg[k_][j],rg[k_+1][j],rg[k_+1][i]]),ln('3B3966',1.6*s,.8))
            if l>.6:m_=sum(rg[k_][z]+rg[k_+1][z] for z in(i,j))/4;c.drawPath(smooth([rg[k_][i]*.5+m_*.5,rg[k_][j]*.6+m_*.4,rg[k_+1][j]*.5+m_*.5,m_],30),pt('FFFFFF',(l-.6)*1.7))
    c.drawPath(smooth(rg[0],40),pt('4B4980'))
def l_paint(c,t,cam,s):
    sky(c,LS);clouds(c,t)
    for i,(x,w,h) in enumerate(((330,1100,420),(1560,1250,520))):lmount(c,x,850,w,h,sm((t-.4-i*.7)/3.),i+2)
    lmount(c,960,960,1700,640,sm((t-1.6)/3.8),7);band_hill(c,(0,0),.5,945,'8FA860',18,.7,.0024,shade=8)
def l_pool(c,t,cam,s):
    land_(c,(300,0),t);lava(c,(0,0),lambda x:905+10*sin(x*.01));q=smooth([(560,960),(820,900),(1300,890),(1800,905),(2100,960),(2050,1090),(1300,1130),(700,1100)],90);c.drawPath(q,ln('8FA860',44));fill(c,q,'4FB9C4',0,0,extra=lambda c:[c.drawPath(ell(1300+60*sin(t+i),960+i*34,520-60*i,9),pt('9BE3E4',.6)) for i in range(4)])
    for i in range(3):u=(t*.6+i/3)%1;c.drawPath(ell(1270,1000,30+220*u,8+36*u),ln('FFFFFF',5*(1-u)+.5,.9*(1-u)*sm((t-1.4)/.3)))
    fill(c,smooth([(300,1100),(330,1000),(560,966),(820,964),(930,990),(960,1100)],60),'4A4560',10,.3);steam(c,1450,1000,t,16,430,520,.40,1.2)
def l_rocks(c,t,cam,s):
    c.drawPaint(pt('F1E3CF'));[c.drawPath(ell(500+i*920,860,330,46),pt('CDB79C')) for i in range(2)];k=back((t-.2)/.4);j=back((t-1.8)/.4)
    if k>0:
        c.save();c.translate(500,830);c.scale(k,k);c.rotate(3*sin(t*1.3));fill(c,smooth([(-250,10),(-230,-190),(-90,-330),(120,-310),(240,-170),(230,10),(0,40)],60),'E3B08C',34,.25,extra=lambda c:[c.drawPath(tube([[-300,-40-i*70],[0,-70-i*66],[300,-30-i*74]],[13]*3,18),pt(('F3D6B8','C98C6B')[i%2])) for i in range(5)]);c.restore()
    if j>0:c.save();c.translate(1420,640);c.scale(j,j);shard(c,0,0,.86,t);c.restore()
    label(c,'RHYOLITE',500,230,t-.6,92);label(c,'OBSIDIAN',1420,230,t-2.2,92)
def l_glass(c,t,cam,s):
    c.drawPaint(pt(mixc('F1E3CF','2B2A4E',sm(t/1.2))));S=[(300,230,60),(1650,300,40),(1500,850,70),(260,820,46)]
    for w,a in((760,.10),(600,.12),(440,.14)):c.drawCircle(960,540,w*(1+.02*sin(t*2)),pt('5A58A8',a))
    shard(c,960,600,1.45,t*1.2);[neon(c,poly([(x-r*sm((t-1-i*.5)/.4),y),(x+r*sm((t-1-i*.5)/.4),y)],False),CY,.5+.5*sin(t*3+i),.5) for i,(x,y,r) in enumerate(S) if t>1+i*.5];[neon(c,poly([(x,y-r*sm((t-1-i*.5)/.4)),(x,y+r*sm((t-1-i*.5)/.4))],False),CY,.5+.5*sin(t*3+i),.5) for i,(x,y,r) in enumerate(S) if t>1+i*.5]
    label(c,'VOLCANIC GLASS',960,130,t-1.6,86)
def l_zone(c,t,cam,s):
    land_(c,(cam[0],0),t,moss=False);g=flat(930);Z=[(-900,'E3CDB0'),(900,'3A3548'),(1750,'8FA860'),(2500,'D9A48C'),(3400,'E3CDB0')]
    for i,(x0,h) in enumerate(Z):
        x=x0-cam[0];c.save();c.clipPath(poly([(x+70,900),(W+100,900),(W+100,1100),(x-60,1100)]),skia.ClipOp.kIntersect,True);(lava if i==1 else ground)(c,cam,g,h);c.restore()
def l_val(c,t,cam,s):
    land_(c,(700,0),t);lava(c,(0,0),lambda x:935+8*sin(x*.01))
def l_valf(c,t,cam,s):
    for i,(x,y,f) in enumerate(((420,530,lambda c:lmount(c,420,820,900,560,1,3)),(800,380,lambda c:(c.drawPaint(pt('4FB9C4')),[c.drawPath(ell(800,300+q*45,190,8),pt('BFEFF0')) for q in range(5)],steam(c,800,540,t,9,120,300,.6))),(1530,550,lambda c:(c.drawPaint(pt('55506A')),lava(c,(0,0),lambda x:450.,seed=6),lava(c,(300,0),lambda x:600.,seed=7))))):lens(c,x,y,175,f,back((t-3.6-i*1.3)/.4))
def l_heat(c,t,cam,s):
    sky(c,LS);lmount(c,1500,470,1100,330,1,5);lmount(c,400,470,900,260,1,3);c.drawPath(poly([(0,440),(W,440),(W,H),(0,H)]),pt('8A6A5C'))
    for i,h in enumerate(('7A5A52','6B4A4B','5A3B45')):c.drawPath(poly(np.concatenate([spline([(-20,560+i*140),(600,530+i*140),(1300,580+i*140),(1960,550+i*140)],40),[[W+20,H],[-20,H]]])),pt(h))
    for w,a in((1500,.10),(1250,.2),(1000,.5)):c.drawPath(ell(960,1130,w*.62,190*w/1000*(1+.03*sin(t*3))),pt('FF6A2B',a))
    c.drawPath(ell(960,1130,560,130),pt('FFC24B'));u=np.linspace(0,1,24)
    for i,x in enumerate((700,960,1220)):
        S_=np.stack([x+(960-x)*u*.86+16*np.sin(u*9+t*3+i),930-u*480],1);c.drawPath(tube(S_,13),pt('3FA9C9'));[c.drawCircle(*map(float,S_[int(((t*.5+q/5+i*.1)%1)*23)]),15,pt('BDF0FA')) for q in range(5)]
    c.drawPath(ell(960,446,330,26),pt('4FB9C4'));steam(c,960,440,t,14,240,330,.5);label(c,'HEAT BELOW',420,900,t-.8,76);label(c,'WARM WATER',1480,640,t-2.,76)
def landm():
    return[(card(8),Cd(8,'LANDMANNALAUGAR','ICELAND')),
    (154.95,Q(l_paint,dict(x=140,w=(0,560,-.5,5.5),g=flat(1000),s=.6,pose=P(head=-.12,gaze=(1,-.6),bl=(2.,4.6))),z=zin(1.12,1,6),cy=700)),
    (162.0,Q(lambda c,t,cam,s:(land_(c,cam,t),lava(c,cam,lambda x:930+16*sin(x*.006))),dict(x=300,w=(0,980,-1,7),g=lambda x:930+16*sin(x*.006),s=1.),cam=lambda t:(110*t,0))),
    (167.45,Q(l_pool,dict(x=640,g=flat(985),s=1.35,pose=P(crouch=(0.,(.2,.9,1.35)),lean=(.05,(.2,.9,.85)),head=.14,gaze=(1,.8),arm=(None,(.2,.1,(30,-20)),(.3,1.,(98,28))),arm2=(38,10),bl=(2.2,4.),smile=.9)),lambda c,t,cam,s:steam(c,1200,1080,t,8,560,520,.30,1.3,5))),
    (172.9,Q(l_rocks)),(177.4,Q(l_glass)),
    (185.95,Q(l_zone,dict(x=380,w=(0,2650,-1,9.5),g=flat(930),s=1.0),cam=lambda t:(305*t-20,0),dst='D8CBB8')),
    (194.15,Q(l_val,dict(x=860,w=(0,330,-.5,3.2),g=flat(940),s=.9,pose=P(head=(0.,(2.5,1.,-.2)),gaze=(1,-.6),bl=(1.5,5.,8.))),l_valf,z=lambda t:lerp(1.9,1.,sm(t/3.4)),cy=740)),
    (204.9,Q(l_heat)),
    (209.75,Q(lambda c,t,cam,s:(land_(c,(500+30*t,0),t),lmount(c,700,1120,2300,480,1,6),ground(c,(0,-0),lambda x:760+.00022*(x-760)**2,'C98C6B')),dict(x=500,w=(0,190,-.6,1.6),g=lambda x:760+.00022*(x-760)**2,s=1.,pose=P(head=-.05,arm=(None,(1.9,.1,(20,-40)),(2.,.6,(70,-165))),bl=(2.8,),smile=1.),wind=(-150,10)),z=zin(1.1,1.,5),cy=620)),
    (214.85,Q(lambda c,t,cam,s:(land_(c,(1500,0),t),lava(c,(500,0),flat(930))),dict(x=560,w=(0,240,-.6,1.2),g=flat(930),s=1.3,pose=P(arm=(None,(2.,.1,(20,-40)),(2.1,.5,(36,-88))),arm2=(None,(2.,.1,(20,-40)),(2.1,.5,(46,-70))),head=(0.,(2.,.5,.08)),bl=(1.5,3.))),lambda c,t,cam,s:(c.drawPaint(pt('E8F6FF',.55*sm((t-1.2)/2.4))),frost(c,sm((t-1.)/3.)),[c.drawCircle((i*173+t*60*(1+i%3)+30*sin(t+i))%1960,(i*97+t*170*(1+.3*(i%4)))%1120,4+i%5,pt('FFFFFF',sm((t-1)/1.))) for i in range(70)])))]
# ================================================================ 7 PAMUKKALE
PS=[(0,'5DB7E6'),(170,'86CAEC'),(330,'AEDDF1'),(470,'D3EDF4'),(590,'EEF6F2')]
BF=dict(boot='E9A57C')
def tier(c,x,y,w,d,t,k=1.,wat='5CCBDD',fall=True,seed=0,wh='FFFFFF'):
    """one travertine basin: white rim, blue pool, dripstone front"""
    q=smooth([(x-w/2,y),(x-w*.42,y+d*.62),(x-w*.2,y+d*.98),(x+w*.1,y+d*1.04),(x+w*.36,y+d*.78),(x+w/2,y+d*.1),(x+w*.46,y+d*2.2),(x-w*.44,y+d*2.2)],80);fill(c,q,'E6EEF2',0,0,extra=lambda c:[c.drawPath(tube([[x-w*.5+i*w/16,y-10],[x-w*.5+i*w/16+6*sin(i*2+seed),y+d*2.4]],[w*.012,w*.024]),pt('FFFFFF' if i%2 else 'CFDDE8')) for i in range(17)])
    if fall:
        for i in range(6):X=x-w*.36+i*w*.14;[rect(c,X+4*sin(i),y+d*(.6+((t*1.3+i*.37+j*.33)%1)*1.4),5,d*.22,'8FDDEA',.8) for j in range(3)]
    rm=smooth([(x-w/2,y),(x-w*.44,y-d*.30),(x-w*.1,y-d*.46),(x+w*.3,y-d*.36),(x+w/2,y+d*.06),(x+w*.38,y+d*.62),(x+w*.1,y+d*.88),(x-w*.2,y+d*.82),(x-w*.44,y+d*.48)],80);c.drawPath(rm,pt(wh));c.save();c.translate(x,y+d*.2);c.scale(.93,.82);c.translate(-x,-y-d*.2);fill(c,rm,wat,d*.12,.15,light=np.array([0,1.]),extra=lambda c:[c.drawPath(ell(x-w*.1+w*.2*i+14*sin(t*.8+i),y+d*(.05+.2*(i%3)),w*.09,3.5),pt('D6F6FA',.9)) for i in range(4)]);c.restore()
_TR={}
def terr(c,t,top,rows,sc=1.,seed=1,col='F1F5F8',x0=-160,x1=W+200,dry=.22,grow=1.13):
    """a natural travertine hillside: long uneven ledges, pools of all sizes, some dry, stone curtains between them"""
    key=(seed,rows,sc,x0,x1,grow)
    if key not in _TR:
        g=np.random.default_rng(seed);R=[];off=0.
        for j in range(rows):
            z=sc*grow**j;P=[];x=x0-g.uniform(0,300)*z
            while x<x1:
                w=g.choice([130,190,260,380,560],p=[.12,.2,.26,.26,.16])*g.uniform(.8,1.2)*z;P.append((x,w,w**.72*g.uniform(.5,.95),g.uniform(0,1),g.uniform(-10,10)*z));x+=w*g.uniform(.93,1.0)
            R.append((off,z,P,g.uniform(0,6.28),g.uniform(.002,.004)));off+=104*z*g.uniform(.85,1.15)
        _TR[key]=R
    for j,(off,z,P,ph,fr) in enumerate(_TR[key]):
        b=lambda x:top(x)+off+16*z*sin(x*fr+ph)
        X=[];Y=[]
        for x,w,d,r,h in P:
            for u in np.linspace(.02,.98,11):X.append(x+u*w);Y.append(b(x+u*w)+h+d*max(0,sin(pi*u))**.55)
        F=np.stack([X,Y],1);bk=np.array([[q,b(q)-9*z] for q in np.arange(x1+60,x0-400,-60.)])
        c.drawPath(poly(np.concatenate([F,[[F[-1][0],1300],[F[0][0],1300]]])),pt(mixc('DDE7EE',col,.35)))
        for i,(x,w,d,r,h) in enumerate(P):
            for k in range(max(3,int(w/(34*z)))):
                u=(k+.5+.3*sin(k*3.7+i))/max(3,int(w/(34*z)));q=x+u*w;y0=b(q)+h+d*max(0,sin(pi*u))**.55;l=(26+62*((k*37+i*13)%10)/10)*z;c.drawPath(tube([[q,y0-2],[q+2*sin(k*2.+i),y0+l*.6],[q+3*sin(k+i),y0+l]],[13*z,8*z,2.],8),pt('F6F9FB' if (k*7+i)%2 else 'D3DFE8'))
        c.drawPath(poly(np.concatenate([F,bk])),pt('FFFFFF'))
        for i,(x,w,d,r,h) in enumerate(P):
            m=min(13*z,w*.1);top_=[(x+m+u*(w-2*m),b(x+m+u*(w-2*m))+h*.4+3*z*sin(i+u*5)) for u in(.03,.3,.65,.97)];bot=[(x+m+u*(w-2*m),b(x+m+u*(w-2*m))+h+(d-8*z)*max(0,sin(pi*u))**.6) for u in(.88,.6,.3,.1)]
            if d-8*z<8:continue
            q=smooth(top_+bot,40)
            if r<dry:c.drawPath(q,pt('E9E4DA'));continue
            c.drawPath(q,pt(mixc('7FD6E4','3FB4D2',r)))
            c.save();c.clipPath(q,skia.ClipOp.kIntersect,True);[c.drawPath(ell(x+w*(.3+.4*k)+8*sin(t*.8+i+k),b(x+w*.5)+h+d*(.25+.3*k),w*.12,2.6*z),pt('D9F6FA',.9)) for k in(0,1)];c.restore()
            if d<8*z+6:continue
def ledge(c,g,seed=5,t=0.,x0=-60,x1=W+100):
    """dry white rim in front: the explorer walks on this, not on the water"""
    x=np.arange(x0,x1,30.);y=np.array([g(q)-26+7*sin(q*.006+seed) for q in x]);fill(c,poly(np.concatenate([np.stack([x,y],1),[[x1,1300],[x0,1300]]])),'FBFCFD',0,0)
    for i in range(26):
        q=x0+i*83+30*sin(i*2.3);c.drawPath(ell(q,g(q)+34+46*abs(sin(i*1.7)),44+26*sin(i*3.1),3.5),pt('D7E2EA'))
def cotton(c,t,cam=(0,0),n=5,S=PS,x0=0):
    sky(c,S);clouds(c,t,a=.95);band_hill(c,cam,.1,640,'A9BFC9',40,1.,.0016);fill(c,smooth([(-200,1200),(-200,620),(300,470),(1000,400),(1700,470),(2150,640),(2150,1200)],100),'F4F8FA',20,.10)
    terr(c,t,lambda x:470+.00007*(x-950)**2+x0*0,5,1.05,seed=11)
STP=lambda x:940-88*sum(sm((x-a)/110) for a in(520,900,1280))
def p_stairs(c,t,cam,s):
    sky(c,PS);clouds(c,t);cotton_(c,t,cam);x=np.arange(-60,W+400,8.);g=lambda q:STP(q);Pp=poly(np.concatenate([np.stack([x,[g(q)+4 for q in x]],1),[[W+400,1200],[-60,1200]]]));fill(c,Pp,'FFFFFF',0,0,extra=lambda c:[c.drawPath(tube([[a+20+i*22,g(a+20+i*22)+20],[a+14+i*22,1100]],[3,10]),pt('D5E2EB')) for a in(520,900,1280) for i in range(5)])
    for a,b in((60,500),(660,880),(1040,1260),(1420,2000)):y=g((a+b)/2);fill(c,smooth([(a,y+50),(a+30,y+40),(b-30,y+40),(b,y+50),(b-40,y+82),(a+40,y+82)],50),'5CCBDD',0,0,extra=lambda c,a=a,b=b,y=y:[c.drawPath(ell((a+b)/2+30*sin(t+i),y+50+i*10,(b-a)*.3,2.5),pt('D6F6FA')) for i in range(3)])
def cotton_(c,t,cam):
    fill(c,smooth([(-200,1200),(-200,560),(400,430),(1100,330),(2150,300),(2150,1200)],100),'EAF1F5',20,.10)
    for j in range(4):
        if j==0:terr(c,t,lambda x:500-.085*x,5,.72,seed=7)
def p_wade(c,t,cam,s):sky(c,PS);cotton_(c,t,cam);tier(c,1000,800,2700,330,t,fall=False)
def p_wadef(c,t,cam,s):
    m=s.m;f=m.F[min(int(round(t*FPS)),len(m.F)-1)];x=m.wx(f['X'])
    c.save();c.clipRect(skia.Rect.MakeLTRB(x-150,968,x+160,1036));rect(c,x-150,968,310,140,'5CCBDD',.62);c.restore()
    for i in range(3):u=(t*.7+i/3)%1;c.drawPath(ell(x+6,972,40+190*u,8+30*u),ln('FFFFFF',5*(1-u)+.5,.9*(1-u)))
    steam(c,960,980,t,10,800,420,.30*sm((t-3.4)/1.),1.2)
def p_name(c,t,cam,s):
    c.drawPaint(pt('7FC9EA'));g=np.random.default_rng(2)
    for i in range(26):
        x,y=g.uniform(-60,W+60),g.uniform(640,1100);k=back((t-.2-i*.05)/.4)
        if k>0:
            x0=x;x=x+16*sin(t*1.6+i*.9);y=y+5*sin(t*2.1+i);c.drawPath(tube([[x0,1150],[(x0+x)/2+8,(1150+y)/2],[x+6,y]],[8,7,6],12),pt('6E8B4E'));[c.drawCircle(x+a*34*k,y+b*30*k,46*k,pt('FFFFFF' if q else 'E4EEF5')) for q,(a,b) in enumerate(((0,.5),(-1,0),(1,0),(0,-.9)))]
    k=back((t-1.8)/.4)
    if k>0:c.save();c.translate(960,400);c.scale(k,k);text(c,'COTTON PALACE',9,12,240,'3E86A8');text(c,'COTTON PALACE',0,0,240,'FFFFFF');text(c,'PAMUKKALE',0,-230,110,NV);c.restore()
SL=lambda x:340+.00016*x*x+.10*x
def p_min(c,t,cam,s):
    sky(c,PS);x=np.arange(-20,W+40,20.);y=np.array([SL(q) for q in x]);n=11;gr=sm((t-4.)/5.)
    c.drawPath(poly(np.concatenate([np.stack([x,y],1),[[W+20,H],[-20,H]]])),pt('A98B74'));c.drawPath(poly(np.concatenate([np.stack([x,y+130],1),[[W+20,H],[-20,H]]])),pt('8E7264'))
    c.drawPath(poly(np.concatenate([np.stack([x,y+6],1),np.stack([x,y-54*gr*(.6+.4*np.sin(x*.012)**2)],1)[::-1]])),pt('FFFFFF'));c.drawPath(tube([[-20,900],[90,700],[60,480],[140,SL(140)-10]],[30,28,26,22],30),pt('4FBCD0'))
    Y=y-54*gr*(.6+.4*np.sin(x*.012)**2);u=min(1,t/2.2);m=x>120;xx,yy=x[m],Y[m];k=max(3,int(len(xx)*u));c.drawPath(tube(np.stack([xx[:k],yy[:k]-10+3*np.sin(xx[:k]*.05-t*8)],1),13),pt('5CCBDD'))
    g=np.random.default_rng(4)
    for i in range(60):
        v=(t*.16+g.uniform())%1;X=130+v*1800
        if X<120+1800*u:
            ds=g.uniform()<.55 and t>4;Yy=float(np.interp(X,x,Y));q=(v*7+g.uniform())%1;c.drawCircle(X,Yy-12+(16*q if ds else 5*sin(i)),7,pt('FFFFFF'));c.drawCircle(X,Yy-12+(16*q if ds else 5*sin(i)),7,ln('3E86A8',2))
    label(c,'SPRING WATER + MINERALS',760,200,(t-1.2) if t<5 else -1,74,tail=(-100,215));label(c,'CALCIUM CARBONATE',1180,250,t-5.2,80,tail=(-40,330));steam(c,170,370,t,6,60,260,.4,.8)
def p_grow(c,t,cam,s):
    q=t*.9%1;sky(c,lerpsky(PS,GOLD,.5+.5*sin(t*5)));c.drawPath(poly([(0,600),(W,820),(W,H),(0,H)]),pt('A98B74'));k=sm(t/4.2)
    for i in range(6):
        e=sm(k*2.2-i*.2);x=(150,455,830,1150,1500,1840)[i];y=(588,632,700,752,800,850)[i];w=(330,430,520,340,560,420)[i]
        if e>0:tier(c,x,y-90*e,w*e,(44,56,62,42,70,52)[i]*e,t,wat=('6FD0E0','5CCBDD','52BFD8')[i%3],seed=i)
    label(c,'TRAVERTINE',1300,260,t-2.2,120)
def p_split(c,t,cam,s):
    c.drawPaint(pt('CFE9F5'));c.save();c.clipPath(poly([(0,0),(1010,0),(910,H),(0,H)]),skia.ClipOp.kIntersect,True);c.drawPaint(pt('BFE0F2'));[c.drawCircle((i*137+30*sin(t+i))%980,(i*83+t*120)%1120,6+i%6,pt('FFFFFF')) for i in range(40)]
    for x,h in((180,400),(420,560),(690,460)):c.drawPath(poly([(x-150,H),(x-30,H-h),(x+40,H-h*.9),(x+170,H)]),pt('FFFFFF'));c.drawPath(poly([(x+40,H-h*.9),(x+170,H),(x+20,H)]),pt('9CCBE6'))
    c.restore();c.save();c.clipPath(poly([(1010,0),(W,0),(W,H),(910,H)]),skia.ClipOp.kIntersect,True);c.drawPaint(pt('FFE3B8'));tier(c,1470,760,900,130,t);steam(c,1470,760,t,16,340,560,.6,1.2);therm(c,1110,760,420,.25+.6*sm((t-2.6)/1.8));c.restore();c.drawPath(poly([(1004,0),(1016,0),(916,H),(904,H)]),pt('FFFFFF'));label(c,'LOOKS ICY',440,170,t-.5,96);label(c,'WARM SPRINGS',1350,200,t-2.8,96)
def column(c,x,y,h,w,br=False,col='E8D8BC'):
    fill(c,poly([(x-w/2,y),(x-w*.42,y-h),(x+w*.42,y-h),(x+w/2,y)]),col,0,0,extra=lambda c:[rect(c,x-w*.36+i*w*.2,y-h,w*.06,h,dk(col,.18)) for i in range(4)]+[rect(c,x+w*.18,y-h,w,h,'5B4A6E',.18)]);rect(c,x-w*.72,y-22,w*1.44,24,dk(col,.06))
    if br:c.drawPath(poly([(x-w*.6,y-h-4),(x-w*.2,y-h-34),(x+w*.1,y-h-6),(x+w*.6,y-h-26),(x+w*.6,y-h+8),(x-w*.6,y-h+8)]),pt(col))
    else:rect(c,x-w*.78,y-h-34,w*1.56,36,col);rect(c,x-w*.9,y-h-52,w*1.8,20,lt(col,.25))
def hiera(c,cam,t,S=None):
    sky(c,S or GOLD);clouds(c,t,cam=cam[0]);band_hill(c,cam,.12,680,'B9A6B4',40,1.,.0016);band_hill(c,cam,.25,780,'C9B38C',26,2.,.002)
    c.save();c.translate(-cam[0]*.35,0)
    for r in range(7):c.drawPath(poly(spline([(1500-460+r*46,800+r*4),(1500-300+r*30,690+r*18),(1500,650+r*22),(1500+300-r*30,690+r*18),(1500+460-r*46,800+r*4)],40),False),ln('E8D8BC' if r%2 else 'C7AE8C',17))
    c.restore();x=lambda q:q-cam[0]*.7
    for i,q in enumerate((250,430,610,1000,1180,1700,1900,2150)):column(c,x(q),905,[420,420,420,260,420,420,330,420][i],56,i in(3,6))
    for a,b in((250,610),(1700,1700)):rect(c,x(a)-60,905-420-92,b-a+120,44,'DCC8A6')
def p_rise(c,t,cam,s):
    y=700*sm((t-.2)/2.6);c.save();c.translate(0,y-700);hiera(c,(0,0),t);ground(c,(0,0),flat(930),'D9C196');c.restore();c.save();c.translate(0,y);fill(c,smooth([(-100,1200),(-100,340),(960,290),(2020,340),(2020,1200)],80),'F4F8FA',14,.1);terr(c,t,lambda x:390+.00005*(x-960)**2,6,1.1,seed=23);c.restore()
def p_rain(c,t,cam,s):
    c.drawPaint(pt('F4F8FA'));k=sm((t-.8)/3.5);R=(('C4552B',560),('EE8A2E',480),('FFC83D',405),('8FD06A',335),('3FC1C0',270),('1F86D6',195),('1457A8',105))
    terr(c,t,lambda x:40+.03*x,10,1.0,seed=31,grow=1.05)
    for h,r in R:
        a=np.linspace(0,2*pi,44,endpoint=False);q=r*back(k*1.6-(560-r)/900)
        if q>4:c.drawPath(smooth(np.stack([960+np.cos(a)*q*1.35*(1+.05*np.sin(a*5+r+t*.3)),560+np.sin(a)*q*.8*(1+.05*np.sin(a*7+r))],1),160),pt(h))
def pamuk():
    return[(card(7),Cd(7,'PAMUKKALE','TÜRKIYE')),
    (222.45,Q(p_stairs,dict(x=120,w=(0,1500/.8,-.5,7.5),g=STP,s=.8,cols=BF),z=zin(1.,1.05,6),sh=False)),
    (228.5,Q(p_wade,dict(x=500,w=(0,560,-1,3.),g=flat(1010),s=1.3,cols=BF,pose=P(crouch=(0.,(3.2,.6,.75)),lean=(.05,(3.2,.6,.72)),arm=(None,(3.1,.1,(30,-10)),(3.2,.7,(96,34)),(5.2,.8,(84,-60))),head=.05,gaze=(1,.6),bl=(1.6,4.4),smile=(.4,(4.2,.4,1.)))),p_wadef,sh=False)),
    (236.0,Q(p_name)),(239.9,Q(p_min)),(249.65,Q(p_grow)),(254.65,Q(p_split)),(260.9,Q(p_rise)),
    (264.3,Q(lambda c,t,cam,s:(hiera(c,cam,t),ground(c,cam,flat(930),'D9C196')),dict(x=300,w=(0,1500,-1,10),g=flat(930),s=1.,pose=P(bl=(1.,3.7,6.6),head=(0.,(1.,1.,-.2),(5.,1.,-.05)),gaze=(1,-.5))),cam=lambda t:(120*t,0),dst='EBDCBE')),
    (272.95,Q(lambda c,t,cam,s:(cotton(c,t,S=SUNS),ledge(c,flat(985),t=t)),dict(x=420,g=flat(1000),s=1.2,cols=BF,pose=P(arm=(24,-98),head=-.05,bl=(1.2,3.2)),wind=(-90,40)),z=zin(1.08,1,5))),
    (278.15,Q(p_rain))]
SH=wadi()+landm()+pamuk()
