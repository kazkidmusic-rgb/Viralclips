from h17 import *
# ================================================================ opening
def bedrock(c,t,x=1290,s=1.,o=True):deep(c,t);orbrock(c,x,905,s,t,o);c.drawCircle(x-20,690,330*s,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeRadial(skia.Point(float(x-20),690.),330*s,[col('FFF3C8',.26),col('FFF3C8',0)])))
@shot(0.)
def rov0(c,t,T):
    b=wd(0,'and its camera')-.1;B=b-T+t;wideview(c,t,lerp(-260,560,sm(t/max(1.,B))),430,lerp(40,21,sm((T-b+.6)/1.2)));T_(c,'THE SEA FLOOR NEAR ALASKA',t+1 if T<b else -1,76);T_(c,'THE CAMERA STOPS AT A ROCK',T-b,76,bg=YE);rl(c)
@shot(v(1)-.2)
def gold0(c,t,T):
    b=wd(1,'and nobody')-.1;u=T-b
    if u<0:z=1+.05*t;cam_(c,1.52*z,1290,690);bedrock(c,t,1290);c.resetMatrix();T_(c,'SOMETHING GOLDEN',t-.15,92,bg=YE);rl(c);label(c,'ENLARGED CAMERA VIEW',330,1010,9.,38)
    else:
        ctrlroom(c,t,lambda c:(c.translate(1065-1290,470-690),bedrock(c,t,1290,1.)));pp(c,'ct1',u,300,1030,1.36,CREW8[0],1,curious=.9,arm=((50,-40),(.9,.6,(70,-150))),head=(0.,(1.6,.4,.07)));pp(c,'ct2',u,1740,1030,1.36,SCI[0],-1,awe=(.2,(.6,.5,.8)),arm=((50,-40),(.4,.6,(120,-130)),(2.4,.5,(60,-60))));T_(c,'NOBODY CAN SAY WHAT IT IS',u,76);rl(c,960,1022)
@shot(v(2)-.2)
def wait0(c,t,T):
    lab(c,t);
    with part(c,'tab') as q:table(q,500,1160,800,1070,'A9B9C4')
    with part(c,'tank') as q:q is not c and rect(q,770,624,120,170,'FFFFFF')
    G(c,830,793,1.);rr(c,-60,-160,120,160,14,pt('DFF1F4',.6));rect(c,-60,-120,120,120,'BFE0E6',.55);orb(c,0,-15,.15);c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-60,-160,120,160),14,14),ln('8FB0BA',6));rr(c,-68,-180,136,24,8,pt('5E7A88'));c.restore()
    lens(c,1400,620,170,lambda c:(c.drawPaint(pt('D3EAEE')),orb(c,1400,640,1.25,2*sin(t*.8),t)),back((t-.3)/.4));label(c,'ENLARGED',1400,850,t-.5,46)
    for i,y in enumerate((2023,2024,2025,2026)):
        k=sm((t-.4-.75*i)/.35)
        if k>0:G(c,700+i*290,290,k);rr(c,-120,-84,240,168,18,pt('FFFFFF'));rect(c,-120,-84,240,40,RD);text(c,str(y),0,46,92,NV if y<2026 else 'C2382E');c.restore();i<3 and arrow(c,(828+i*290,290),(862+i*290,290),NV,sm((t-.9-.75*i)/.3),10)
    pp(c,'wt1',t,250,1030,1.36,SCI[1],1,focus=.6,arm=((50,-40),(1.4,.6,(66,-140)),(3.6,.5,(50,-50))),head=(0.,(1.5,.5,-.06)));T_(c,'MORE THAN TWO AND A HALF YEARS',t-.15,70);rl(c)
@shot(v(3)-.2)
def ten0(c,t,T):tenshelf(c,t);T_(c,'TEN REAL FINDS',t-.15,88)
@shot(v(4)-.2)
def cat0(c,t,T):
    coastbr(c,t,tide=46);x=980+34*sin(t*1.1);c.save();phone(c,x,905,2.0,-9+5*sin(t*1.1),t);c.restore();y=905;c.drawPath(poly([(q,y-14+16*sin(t*.9)+10*sin(q*.01+t*1.6)) for q in range(-20,1980,40)]+[(q,y+70+12*sin(q*.01+t*1.2)) for q in range(1960,-60,-40)]),pt('F2F7F4',.72));T_(c,'NUMBER 10: A TELEPHONE',t-.15,80,bg=YE);label(c,'SIMPLIFIED ILLUSTRATION · NOT THE REAL SHAPE',1310,1000,9.,50)
# ================================================================ 10 the orange phones
card(ve(4)+1.0,10)
@shot(v(5)-.2)
def beach10(c,t,T):
    coastbr(c,t);bits(c,t,8,4);phone(c,1330,930,.30,-16,t);pp(c,'be1',t,300,980,1.15,SUR[0],1,w=(0,389.5,.1,4.2),curious=(.2,(3.2,.6,.9)),head=(0.,(4.2,.5,.10)),arm=(None,(4.5,.5,(96,-60))));T_(c,'BRITTANY, FRANCE · 1980s',t+1,76);rl(c)
@shot(v(6)-.2)
def phone10(c,t,T):
    b=wd(6,'and every')-.1;rect(c,-20,-20,1960,1200,'D9C49A');g=np.random.default_rng(7);[c.drawPath(ell(g.uniform(0,1920),g.uniform(0,1080),g.uniform(4,12),g.uniform(3,6)),pt(('C4AC7E','E6D5B0','B39A6E')[i%3])) for i in range(150)];z=sin(t*.7);c.drawPath(poly([(x,150+36*z+16*sin(x*.006+t*.5)) for x in range(-20,1980,40)]+[(1980,-40),(-20,-40)]),pt('EAF3F0',.95));c.drawPath(poly([(x,110+36*z+16*sin(x*.006+t*.5)) for x in range(-20,1980,40)]+[(1980,-40),(-20,-40)]),pt('7FB4C4'))
    c.drawPath(ell(990,806,440,40),pt('A88E62',.5));phone(c,990,800,4.0,-5,t);TT(c,t,T,b+.4,'ORANGE PLASTIC','TELEPHONES SHAPED LIKE GARFIELD',88,66);label(c,'SIMPLIFIED ILLUSTRATION · NOT THE REAL SHAPE',1310,1000,9.,50)
@shot(v(7)-.2)
def years10(c,t,T):
    n=min(3,int(t/1.75));e=sm((t-n*1.75)/.5) if n else 1.
    if e<1:c.save();c.translate(-1920*e,0);year10(c,t,n-1);c.restore()
    c.save();c.translate(1920*(1-e),0);c.clipRect(skia.Rect.MakeWH(1920,1080));year10(c,t,n);c.restore()
    T_(c,'YEAR AFTER YEAR',t-.15,84);rl(c)
def year10(c,t,n):
    L=[(SUR[0],SUR[1],'1980s'),(SUR[1],SUR[2],'1990s'),(BRO[0],SUR[0],'2000s'),(SUR[2],BRO[1],'2010s')][n];t0=n*1.75
    coastbr(c,t,sk=(('9CC4DA','C9DEE2','EFE6D2'),('A9B6C4','C6CED4','DCDDD8'),('E0B48E','EFD0A8','F8E6C4'),('8FC0E0','BFDCE8','E6ECE0'))[n],tide=(0,-14,10,-6)[n]);bits(c,t,10,10+n)
    pp(c,'yr%da'%n,t,560,985,1.2,L[0],1,crouch=(.1,(t0+.4,.5,.45)),lean=(.05,(t0+.4,.5,.34)),arm=((60,-20),(t0+.5,.5,(88,30))),arm2=(20,10),hold=bagl);pp(c,'yr%db'%n,t,1330,1000,1.2,L[1],-1,arm=((40,-10),(t0+.6,.5,(76,-60))),smile=.3,gaze=(1,.5),hold=lambda c,h1,h2:(c.save(),c.translate(float(h1[0])+6,float(h1[1])+2),c.scale(.6,.6),fill(c,smooth([(-22,8),(-26,-6),(-4,-13),(20,-9),(25,6),(4,12)],26),'F0862E',5,.24),c.restore()))
    label(c,L[2],960,300,9.,84,bg=YE)
def bagl(c,h1,h2):c.save();c.translate(float(h2[0]),float(h2[1])-4);c.scale(.8,.8);bagh(c);c.restore()
@shot(v(8)-.2)
def suspect10(c,t,T):
    b=wd(8,'but nobody')-.1;B=b-T+t;sky(c,[(0,'6E7E94'),(220,'8E9CAE'),(430,'AEB8C2')]);clouds(c,t,26,110,'DCE2E8',n=6,s0=170);rect(c,-20,470,1960,700,'3E6A82')
    c.save();clipr(c,-20,-20,1960,690+10*sin(t*1.2));cont(c,960+40*sin(t*.4),960+16*sin(t*1.1),.82,-9+4*sin(t*.9),'B5583E');c.restore()
    [c.drawPath(poly([(x,690+i*90+14*sin(x*.006+i*1.9+t*1.1)) for x in range(-20,1980,40)]+[(1980,1200),(-20,1200)]),pt(('3A647C','335A72','2C5068','26465C','203E54')[i])) for i in range(5)];question(c,960,430,210,back((T-b)/.35));TT(c,t,T,b,'THE THEORY: A LOST CONTAINER','NOBODY KNOWS WHERE TO LOOK',68,74);SC(c,s='HOW IT MIGHT HAVE BEEN',x=330)
@shot(v(9)-.2)
def farmer10(c,t,T):
    b=wd(9,'a farmer')-.1;B=b-T+t;dune(c,t);pp(c,'fa2',t,1250,1010,1.34,SUR[1],-1,curious=.6,arm=((40,-20),(B+.8,.6,(66,-70)),(B+2.,.5,(44,-30))));pp(c,'fa3',t,1540,1025,1.34,SUR[2],-1,curious=.7,smile=.4,arm=((50,-50),(B+1.4,.6,(84,-90))));pp(c,'fa1',t,180,1010,1.34,MORV,1,w=(0,389.5,.1,3.2),smile=.5,arm=(None,(3.3,.5,(98,-110)),(4.4,.5,(70,-60))));TT(c,t,T,b+.5,'2019','RENÉ MORVAN REMEMBERS SOMETHING',110,68);rl(c,960,1022)
@shot(v(10)-.2)
def storm10(c,t,T):
    b=wd(10,'and a cave')-.1;u=T-b
    if u<0:
        sky(c,[(0,'3A465C'),(200,'4E5C72'),(400,'6A7688')]);clouds(c,t,70,120,'5E6A80',n=8,s0=230);[c.drawPath(poly([(x,520+i*110+(44-3*i)*sin(x*.0052+i*1.9+t*(1.3+.1*i))+12*sin(x*.017+t*2+i)) for x in range(-20,1980,30)]+[(1980,1200),(-20,1200)]),pt(('4A6A7E','3E5E74','34546A','2A485E','203C52')[i])) for i in range(5)];[c.drawPath(poly([(x,520+i*110+(44-3*i)*sin(x*.0052+i*1.9+t*(1.3+.1*i))+12*sin(x*.017+t*2+i)) for x in range(-20,1980,30)],False),ln('C9DAE2',5,.5)) for i in range(5)];rain(c,t,.8) if 0 else rainf(c,t,80,.35);c.drawPath(poly([(1960,1100),(1960,260),(1820,300),(1700,420),(1660,620),(1580,760),(1560,1100)]),pt('2E3644'));T_(c,'A STORM, LONG AGO',t-.15,84)
    else:
        caves(c,t);scrap(c,1420,800,1.,-14,7);phone(c,1130,930,.28,-12,t);phone(c,1230,950,.28,14,t);phone(c,1010,945,.28,5,t,False);phone(c,1090,965,.28,-24,t,False);phone(c,930,925,.28,9,t);pp(c,'st1',u,250,1000,1.14,BRO[0],1,w=(0,199.5,.0,1.6),awe=(.2,(1.5,.4,.9)),arm=(None,(1.8,.5,(110,-70))),head=(0.,(1.6,.4,.10)));pp(c,'st2',u,60,1030,1.14,BRO[1],1,w=(0,199.5,.2,1.9),curious=1.,head=.06);T_(c,'AND A CAVE WITH ORANGE PHONES',u,70,bg=YE)
    label(c,'HIS MEMORY · EARLY 1980s',815,205,9.,38);rl(c) if u<0 else label(c,'SIMPLIFIED ILLUSTRATION · NOT THE REAL SHAPE',1310,1022,9.,50)
@shot(v(11)-.2)
def way10(c,t,T):
    b=wd(11,'and there')-.1;u=T-b
    if u<0:
        sky(c,[(0,'A9C4D4'),(240,'CBDADD'),(470,'E6E6DC')]);clouds(c,t,12,100,n=5,s0=140);rect(c,-20,560,1960,300,'5E93A6');[c.drawPath(poly([(x,590+i*44+6*sin(x*.01+i*2+t)) for x in range(-20,1980,40)],False),ln('DCEFF2',5,.55)) for i in range(5)];c.drawPath(poly([(1960,1100),(1960,120),(1700,150),(1480,260),(1330,420),(1260,640),(1240,1100)]),pt('5E6468'));c.drawPath(smooth([(1440,960),(1450,700),(1560,560),(1700,540),(1830,640),(1870,960)],50),pt('1E242E'));rect(c,-20,930,1960,200,'7A7C7E');[fill(c,smooth([(x-70,1000+q),(x-50,955+q),(x,944+q),(x+54,958+q),(x+74,1000+q)],30),k,8,.24) for x,q,k in((120,60,'6A6E72'),(460,80,'8A8C8E'),(820,62,'6E7276'),(1180,84,'85888A'))]
        for i,(k,x) in enumerate(((SUR[2],-150),(SUR[1],60),(MORV,330))):pp(c,'wy%d'%i,t,x,968,1.12,k,1,w=(0,959.5,.0,7.6),curious=.5)
        T_(c,'HE SHOWS THE WAY',t+.2,84)
    else:remains(c,t);pp(c,'re1',u,330,1010,1.24,SUR[1],1,w=(0,104.5,.0,1.),awe=(.2,(1.,.4,.8)),arm=(None,(1.2,.5,(110,-60))),head=.06);T_(c,'WHAT WAS LEFT OF A CONTAINER',u,70,bg=YE)
    rl(c,300 if u<0 else 1690)
def remains(c,t):caves(c,t,seed=9);scrap(c,1330,760,1.5,-11,8);scrap(c,960,900,1.,9,6,'8A4E34');scrap(c,1560,930,.9,22,4,'A8664A');[fill(c,smooth([(x-90,y+40),(x-60,y-20),(x,y-34),(x+70,y-14),(x+96,y+40)],30),'5E636E',9,.25) for x,y in((1130,1010),(1420,1040),(760,1040))]
@shot(v(12)-.2)
def empty10(c,t,T):
    b=wd(13,'and the name')-.1;remains(c,t+5);pp(c,'em1',t,460,1010,1.24,SUR[1],1,sad=.5,arm=((60,-60),(.6,.5,(44,-20)),(3.,.6,(70,-70))),head=(.06,(.6,.5,.14),(2.6,.5,.02)));k=back((T-b)/.35)
    if k>0:G(c,900,480,k);rr(c,-470,-110,940,220,30,pt('F4EBD6'));text(c,'NAME OF THE SHIP',0,-30,56,'5E5048');text(c,'? ? ?',0,76,110,RD);c.restore()
    TT(c,t,T,v(13)+.3,'IT IS EMPTY','THE PHONES HAD ALREADY LEFT',92,70);rl(c)
@shot(v(14)-.2)
def memory10(c,t,T):
    b=wd(14,'for more')-.1;dune(c,t+6);pp(c,'me1',t,560,1020,1.5,MORV,1,smile=.8,arm=((50,-40),(.8,.7,(62,-150)),(3.4,.6,(50,-60))),head=(0.,(1.,.5,-.06)),gaze=(1,-.5));[c.drawCircle(720+i*62,500-i*26,12+6*i,pt('FFFFFF',.9)) for i in range(3)];lens(c,1230,500,270,lambda c:(c.translate(1230-960,500-640),caves(c,t),phone(c,960,850,1.1,-8,t)),back((t-.3)/.4));chip(c,'MORE THAN 30 YEARS',1230,850,(T-b)/.3,64,YE);T_(c,'THE BEST CLUE: ONE MEMORY',t-.15,74);label(c,'SIMPLIFIED ILLUSTRATION · NOT THE REAL SHAPE',1310,1000,9.,50)
# ================================================================ 9 the forgotten tooth
card(ve(14)+1.0,9)
@shot(v(15)-.2)
def hall9(c,t,T):
    b=wd(15,'was looking')-.1;storage(c,t);pp(c,'ha1',t,170,1010,1.34,MATS,1,w=(0,579.5,.1,5.4),curious=.5,arm=(None,(5.7,.6,(104,-104)),(6.9,.6,(112,-50)),(8.1,.6,(100,-140))),head=(0.,(5.5,.5,.05),(6.9,.5,.12),(8.1,.5,-.05)));TT(c,t,T,b,'SUMMER 2021','A MUSEUM IN WASHINGTON',84,76);rl(c)
@shot(v(16)-.2)
def drawer9(c,t,T):
    k=sm((t-.4)/1.3);c.drawPaint(pt('C0C7BE'));rect(c,-20,-20,1960,760,'5E7A78');[rect(c,x,-20,14,760,'4A625F') for x in(300,1606)];drawer(c,960,520,1.,k,lambda c:(tooth(c,0,40,.30,-8),[ (rr(c,x-60,y-44,120,88,8,pt('D9CDB0')),c.drawPath(ell(x,y,34,20),pt(h))) for x,y,h in((-320,-120,'A89A80'),(-320,80,'8E8270'),(320,-110,'B5A68A'),(310,90,'9A8C76'))]));T_(c,'A FORGOTTEN FOSSIL',t-.15,84,bg=YE);rl(c,1690,1022)
@shot(v(17)-.2)
def tooth9(c,t,T):
    b=wd(17,'and it looked')-.1;c.drawPaint(pt('3E4A5E'));c.drawCircle(960,540,620,pt('4A586E'));tooth(c,960+8*sin(t*.5),520,1.55,-3+1.2*sin(t*.7));x0,x1=960-313*1.55,960+313*1.55;k=sm((t-.5)/.7);c.drawLine(x0,870,lerp(x0,x1,k),870,ln('FFFFFF',8));[c.drawLine(x,848,x,892,ln('FFFFFF',8)) for x in(x0,lerp(x0,x1,k))];chip(c,'ABOUT 6 CM',960,945,(t-.9)/.3,60);TT(c,t,T,b,'ONE TOOTH','LIKE A BUNDLE OF COLUMNS',90,76);SC(c,s='SCHEMATIC · ENLARGED',x=330)
@shot(v(18)-.2)
def hippo9(c,t,T):
    b=wd(18,'an extinct')-.1;sky(c,[(0,'9CCDE0'),(240,'C6E2E6'),(460,'F2EBD0')]);clouds(c,t,10,110,n=5,s0=140);wavy(c,520,'8EA886',26,.003,.5);rect(c,-20,600,1960,300,'5E9FB4');[c.drawPath(poly([(x,630+i*46+6*sin(x*.01+i*2+t)) for x in range(-20,1980,40)],False),ln('DCEFF2',5,.55)) for i in range(5)];wavy(c,850,'C9B282',12,.004,1.);q=min(1,t/5.5);desmo(c,lerp(560,980,q),985,2.1,t,1,wk=t*4. if q<1 else 0.);[weed(c,x,1100,'6E9A5E',120,t,i,10) for i,x in enumerate((90,160,1560,1660,1800))];TT(c,t,T,b,'A DESMOSTYLIAN','EXTINCT · BUILT A BIT LIKE A HIPPO',82,64);rl(c,s='OUR IMPRESSION')
@shot(v(19)-.2)
def label9(c,t,T):
    b=wd(19,'and an old')-.1;c.drawPaint(pt('B08A62'));[c.drawLine(-20,90+i*180,1940,80+i*180,ln('9A7650',6)) for i in range(6)];tooth(c,420,640,.62,12);G(c,930,430,1.,-3+.5*sin(t*.9));rect(c,-270,-120,560,270,NV,.2);rect(c,-280,-130,560,270,'F6EDD2');text(c,'Calif.',0,-20,110,'4A3E5E');text(c,'1965',0,94,110,'4A3E5E');c.restore();k=sm((T-b)/.5)
    if k>0:G(c,lerp(2100,1440,k),660,1.,4+.5*sin(t*.8));rect(c,-290,-210,600,440,NV,.2);rect(c,-300,-220,600,440,'F7F3E8');c.save();clipr(c,-276,-196,552,372);c.scale(.36,.36);c.translate(-960,-560);strata(c,0);pp(c,'lb1',0,1000,1010,1.,GEOL,1);c.restore();c.drawRect(skia.Rect.MakeXYWH(-276,-196,552,372),pt('B08A5A',.35));c.restore()
    TT(c,t,T,b,'A HANDWRITTEN LABEL','AND AN OLD PHOTOGRAPH',78,76,True);IL(c)
@shot(v(20)-.2)
def clue9(c,t,T):
    a,b=wd(20,'to a layer')-.1,wd(20,'where a geologist')-.1
    if T<a:
        storage(c,t+4,lit=1);table(c,560,1360,800,1060,'8A6A48');rect(c,760,772,220,16,'F7F3E8');tooth(c,1000,789,.028);lens(c,960,490,150,lambda c:(c.drawPaint(pt('5A6B86')),tooth(c,960,490,.36,3*sin(t*.8))),back((t-.3)/.4));label(c,'ENLARGED',960,700,t-.5,46);pp(c,'cl1',t,420,1020,1.36,MATS,1,focus=.6,arm=((60,-60),(1.,.6,(120,-62))),head=.08);pp(c,'cl2',t,1510,1020,1.36,PYEN,-1,curious=.8,arm=((50,-50),(1.8,.6,(110,-66))),head=.06);T_(c,'TWO RESEARCHERS FOLLOW THE CLUES',t-.15,66)
    else:
        q=T-a;strata(c,t,hl=4,k=sm((q-.5)/.5));rect(c,-20,985,1960,200,'B89468');fill(c,smooth([(600,706),(628,682),(668,690),(684,716),(656,738),(618,734)],30),'8A6444',5,.3)
        pp(c,'cl3',q,-180,1010,1.34,GEOL,1,w=(0,484.5,.5,3.6),focus=.6,arm=((40,-20),(3.5,.45,(84,-120)),(4.1,.2,(94,-24)),(4.5,.35,(84,-120)),(5.0,.2,(94,-24)),(5.5,.35,(84,-120)),(6.,.2,(94,-24))),hold=lambda c,h1,h2:(c.save(),c.translate(float(h1[0]),float(h1[1])),c.rotate(20),c.drawLine(-16,16,16,-34,ln('8A5E3C',8)),rr(c,-4,-46,46,16,3,pt('6A7486')),c.restore()))
        if T<b:arrow(c,(1000,470),(1130,690),YE,sm((q-.7)/.5),16);T_(c,'A LAYER OF ROCK IN CALIFORNIA',q,68)
        else:lens(c,1420,480,170,lambda c:(c.drawPaint(pt('E0C48E')),tooth(c,1420,480,.42,3*sin(t*.8))),back((T-b-.3)/.4));label(c,'THE TOOTH, ENLARGED',1420,712,T-b-.5,46);T_(c,'COLLECTED IN 1965',T-b,84,bg=YE)
    rl(c,960,1022) if T<a else label(c,'ILLUSTRATION · EXACT SPOT NOT SHOWN',1480,1022,9.,42)
@shot(v(21)-.2)
def layers9(c,t,T):
    strata(c,t+20);b=wd(21,'than most')-.1
    for i,(x,y) in enumerate(((760,420),(960,440),(1160,416),(1360,446))):k=back((T-b-.15*i)/.3);k>0 and (c.drawCircle(x,y,46*k,pt('FFFFFF',.9)),tooth(c,x,y,.12*k))
    k=back((t-.5)/.35);k>0 and (c.drawCircle(960,810,92*k,pt(YE)),tooth(c,960,810,.25*k));arrow(c,(330,330),(330,900),'FFFFFF',sm((t-.8)/.8),14);chip(c,'YOUNGER',330,290,(t-.7)/.3,46);chip(c,'OLDER',330,960,(t-1.3)/.3,46);chip(c,'MOST KNOWN FOSSILS',1060,540,(T-b-.5)/.3,48);chip(c,'THIS TOOTH',1230,815,(t-.9)/.3,54,YE);T_(c,'FROM A MUCH EARLIER PERIOD',t-.15,74);SC(c,x=1700)
@shot(v(22)-.2)
def same9(c,t,T):
    b=wd(22,'for more')-.1;c.drawPaint(pt('3E4A5E'));c.drawCircle(960,540,640,pt('4A586E'));tooth(c,510,500+7*sin(t*.9),.95,-4);tooth(c,1410,500+7*sin(t*.9+1),.95,4,'D9BC90');label(c,'EARLIER ANIMAL',510,760,9.,48);label(c,'LATER ANIMAL',1410,760,9.,48);k=sm((t-.5)/1.);arrow(c,(840,500),(lerp(850,1080,k),500),YE,1.,18) if k>0 else None;chip(c,'MORE THAN 15 MILLION YEARS',960,880,(T-b)/.3,70,YE);T_(c,'ALMOST THE SAME',t-.15,88);SC(c)
@shot(v(23)-.2)
def open9(c,t,T):
    b=wd(23,'waiting')-.1;B=b-T+t;storage(c,t+2);k=sm((t-B-.6)/.9);x,y=1008,500;c.drawPath(ell(x+160,y-20,300,220),pt('FFE9B0',.16*k));rr(c,x+4-16*k,y-22,312+32*k,70+26*k,6,pt('8FAAA6'));rr(c,x+120,y+6+14*k,80,16,5,pt('D9C48A'));k>.3 and (tooth(c,x+160,y-16,.03*k,-6),lens(c,1580,470,150,lambda c:(c.drawPaint(pt('8A6A48')),tooth(c,1580,470,.36,3*sin(t*.8))),back((k-.3)/.6)),label(c,'ENLARGED',1580,680,(k-.5)/.5,46));pp(c,'op1',t,560,1010,1.34,MATS,1,smile=(.2,(B+1.2,.5,1.)),arm=((50,-40),(B,.6,(132,-210)),(B+.7,.8,(112,-196))),head=(-.02,(B,.5,-.10)),w=(0,199.5,.0,1.6));T_(c,'WAITING IN A DRAWER',t-.15,84,bg=YE);rl(c)
# ================================================================ 8 the black dust
card(ve(23)+1.0,8)
@shot(v(24)-.2)
def fire8(c,t,T):
    b=wd(24,'a fireball')-.1;village(c,t,1.);[c.drawPath(ell((x0+(26+j*5)*t)%2400-200,y0,w_,h_),pt('6A7698',.30)) for j,(x0,y0,w_,h_) in enumerate(((300,250,230,26),(420,232,150,30),(1300,330,260,24),(1420,312,140,28)))];u=(T-b)/3.4;k=sm(u*3)*(1-sm((u-.72)/.28)) if u>0 else 0
    if u>0:
        p=lambda q:(lerp(150,1500,q),lerp(190,420,q**1.3));q=min(1,u);tr=[p(max(0,q-.30*i/12)) for i in range(13)];k>.01 and (c.drawPath(tube(tr,[17]+[max(.8,15-1.2*i) for i in range(12)],40),pt('FFC98A',.5*k)),c.drawPath(tube(tr[:7],[11,8,6,4,3,2,1],30),pt('FFF0C8',.9*k)),glow(c,*tr[0],190,'FFE2A8',.42*k))
    TT(c,t,T,b,'BRITAIN · FEBRUARY 28, 2021','A FIREBALL',72,96);rl(c)
@shot(v(25)-.2)
def drive8(c,t,T):
    b=wd(25,'a family')-.1;B=b-T+t;driveway(c,t);blackdust(c,1110,990,1.1);pp(c,'dr1',t,300,985,1.22,FAM[0],1,w=(0,484.5,.2,4.2),curious=(.2,(3.6,.5,1.)),arm=(None,(4.4,.5,(100,-40))),head=(0.,(4.2,.5,.10)));pp(c,'dr2',t,60,1010,1.22,FAM[1],1,w=(0,484.5,.4,4.6),curious=.8,head=(0.,(4.6,.5,.10)));TT(c,t,T,b,'WINCHCOMBE, THE NEXT MORNING','DARK STONES AND DUST',66,84);rl(c)
@shot(v(26)-.2)
def pot8(c,t,T):
    b=wd(26,'and collected')-.1;B=b-T+t;c.drawPaint(pt('8E8A88'));g=np.random.default_rng(8);[c.drawPath(ell(g.uniform(0,1920),g.uniform(0,1080),g.uniform(5,16),g.uniform(4,10)),pt(('7E7A78','9C9896')[i%2])) for i in range(160)]
    blackdust(c,410,870,2.0,seed=5);G(c,1130,900,1.);rr(c,-210,-300,420,320,40,pt('E6F2F6'));lv=sum(sm((t-.7-2.3*(j+.64))/.25) for j in range(4));lv>0 and c.drawPath(smooth([(-180,4),(-150,-16*lv),(-40,-38*lv),(70,-34*lv),(150,-14*lv),(180,4),(0,8)],40),pt('3A3638'));c.restore()
    cyc=2.3;u=max(0,t-.7);q=(u%cyc)/cyc;e=sm(q/.36) if q<.5 else 1-sm((q-.58)/.36);x,y=lerp(450,1130,e),lerp(800,520,sin(pi*e*.5))-60*sin(pi*e);loaded=q<.5 and u>0
    loaded and fill(c,smooth([(x-34,y+4),(x-18,y-22),(x+14,y-24),(x+34,y+2),(x+12,y+20),(x-20,y+18)],24),'2A282C',8,.3)
    if .46<q<.66:yy=lerp(y,820,((q-.46)/.2)**2);fill(c,smooth([(x-34,yy+4),(x-18,yy-22),(x+14,yy-24),(x+34,yy+2),(x+12,yy+20),(x-20,yy+18)],24),'2A282C',8,.3)
    G(c,1130,900,1.);rr(c,-210,-300,420,320,40,pt('E6F2F6',.28));c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-210,-300,420,320),40,40),ln('A9C4D0',9));c.drawPath(ell(0,-300,214,40),ln('A9C4D0',10));c.restore();label(c,'SEE-THROUGH POT',1130,985,9.,42)
    gbig(c,x,y-10,1.35);TT(c,t,T,b+.4,'CLEAN GLOVES','AND A CLEAN POT',92,92);label(c,'ENLARGED',300,1010,9.,38);rl(c,1684,1010)
@shot(v(27)-.2)
def rare8(c,t,T):
    b=wd(27,"one that's")-.1;c.drawPaint(pt('26304E'));c.drawCircle(960,560,520,pt('303C5E'));G(c,960,560+8*sin(t*.8),1.,2*sin(t*.5));fill(c,smooth([(-330,40),(-280,-150),(-120,-250),(80,-240),(260,-150),(330,20),(260,180),(60,240),(-160,220),(-300,150)],80),'2C2A30',44,.34);g=np.random.default_rng(5);[c.drawCircle(g.normal(0,130),g.normal(0,90),g.uniform(5,15),pt(('6E6A72','8A8078','4A474E')[i%3])) for i in range(50)];c.restore();TT(c,t,T,b,'A RARE KIND OF METEORITE','RICH IN CARBON',72,92);label(c,'ENLARGED',300,1010,9.,38);IL(c)
@shot(v(28)-.2)
def comp8(c,t,T):
    b=wd(28,'to be sure')-.1;B=b-T+t;lab(c,t);table(c,560,1720,800,1075,'C9D6DC');dish17(c,900,776,.8,lambda c:blackdust(c,0,-14,1.1));dish17(c,1390,776,.8,lambda c:[c.drawPath(ell(((i*53)%300)-150,((i*31)%60)-36,13,8),pt(('8E8A88','A8A4A0','77736F')[i%3])) for i in range(24)]);label(c,'METEORITE',900,900,9.,50);label(c,'DRIVEWAY',1390,900,9.,50);pp(c,'co1',t,350,1020,1.40,SCI[0],1,focus=.6,arm=((60,-60),(.8,.6,(150,-70)),(B,.6,(70,-130)),(B+1.5,.6,(150,-76)),(B+2.7,.6,(96,-110)),(B+3.9,.6,(146,-80))),head=(.06,(B,.5,-.02)));arrow(c,(1060,620),(1230,620),NV,sm((t-1.)/.4),12);arrow(c,(1230,620),(1060,620),NV,sm((t-1.)/.4),12);TT(c,t,T,b,'COMPARED WITH THE DRIVEWAY','WHICH PART CAME FROM SPACE?',70,72);rl(c,1690,1022)
@shot(v(29)-.2)
def water8(c,t,T):
    c.drawPaint(pt('3A3742'));g=np.random.default_rng(12)
    for i in range(26):
        x,y,r=(i%7)*310+g.uniform(-60,60),(i//7)*320+g.uniform(-50,80),g.uniform(100,170);a=np.linspace(0,2*pi,7)[:-1]+g.uniform(0,1);c.drawPath(poly([(x+cos(q)*r*g.uniform(.8,1.1),y+sin(q)*r*g.uniform(.8,1.1)) for q in a]),pt(('56525E','4A4752','625D68')[i%3]))
    for i,(x,y) in enumerate(((520,420),(820,720),(1130,400),(1440,660),(700,960),(1260,920))):k=back((t-.35-.18*i)/.35);k>0 and drop(c,x,y+6*sin(t*1.3+i),38*k,'7FD0F0')
    T_(c,'WATER, LOCKED IN THE MINERALS',t-.15,70,bg=YE);SC(c,s='SCHEMATIC · STRONGLY ENLARGED',x=400)
@shot(v(30)-.2)
def sig8(c,t,T):
    c.drawPaint(pt('DCE9EE'));[rect(c,i*160,-10,80,1100,'E4EFF3') for i in range(12)];k1,k2,k=back((t-.2)/.4),back((t-.9)/.4),back((t-1.7)/.35)
    if k1>0:G(c,520,520+12*sin(t*1.5),k1);drop(c,0,0,170,'5E88A8');c.restore()
    if k2>0:G(c,1400,520+12*sin(t*1.5+.9),k2);drop(c,0,0,170,'5E9AC8');c.restore()
    if k>0:G(c,960,520,k);[c.drawPath(poly([(x,y+16*sin(x*.045+t*1.5)) for x in range(-100,101,8)],False),ln(NV,26)) for y in(-36,36)];c.restore()
    label(c,'WATER IN THE STONE',520,800,t-.3,56);label(c,'WATER ON EARTH',1400,800,t-1.,56);chip(c,'SIMILAR, NOT IDENTICAL',960,900,(t-1.9)/.3,64,YE);T_(c,'A CLOSE CHEMICAL SIGNATURE',t-.15,72);SC(c,s='IDEA ONLY · NO MEASUREMENTS',x=400)
@shot(v(31)-.2)
def ocean8(c,t,T):
    b=wd(31,'but it')-.1;sky(c,[(0,'7FB8DC'),(260,'B5DAE6'),(520,'F0EAD0')]);clouds(c,t,12,120,n=6,s0=150);rect(c,-20,560,1960,620,'3E86AE');[c.drawPath(poly([(x,590+i*84+(6+3*i)*sin(x*(.009-.0008*i)+i*2+t*(.9+.1*i))) for x in range(-20,1980,30)]+[(1980,1200),(-20,1200)]),pt(('4590B6','3A82AA','31749C','29668E','225A80','1B4C70')[i])) for i in range(6)];G(c,960,400+10*sin(t*1.1),1.);drop(c,0,0,120,'9FDCF2');c.restore();chip(c,'A CLUE',560,420,(t-.6)/.3,92,YE);chip(c,'NOT PROOF',1370,420,(T-b)/.3,92);T_(c,'WHERE DID OUR OCEANS COME FROM?',t-.15,68);SC(c)
