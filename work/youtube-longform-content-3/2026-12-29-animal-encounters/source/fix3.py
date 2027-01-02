import shutil
[shutil.copy('old1/'+f,f) for f in('b1.py','b2.py','b3.py')]
import re
def sub(fn,name,new):
    s=open(fn).read();i=s.index(f'def {name}(');j=min([k for k in (s.find('\n@shot',i),s.find('\ndef ',i),s.find('\n# ====',i),s.find('\ncard(',i),s.find('\nPOST=',i),s.find('\nOBJ=',i)) if k>0] or [len(s)]);open(fn,'w').write(s[:i]+new.strip('\n')+s[j:])
def rep(fn,a,b):
    s=open(fn).read();assert s.count(a)==1,(fn,s.count(a),a[:60]);open(fn,'w').write(s.replace(a,b))
for f in('b1.py','b2.py','b3.py'):
    s=open(f).read();open(f,'w').write(s.replace('from h14 import *','from h14 import *\nfrom parts import part,spot',1) if 'from h14 import *' in s else 'from parts import part,spot\n'+s)
# 1 boom above the head, both hands on the pole
rep('b1.py',"hold=boom,arm=((58,-150),),arm2=(20,-132),focus=.4,gaze=(1,-.6))","hold=boomup,arm=((62,-196),),arm2=(-34,-204),focus=.4,gaze=(1,-.6))")
rep('b1.py',"@shot(v(1)-.2)\n","""@shot(v(1)-.2)
""")
s=open('b1.py').read();i=s.index('@shot(v(0)') if '@shot(v(0)' in s else s.index('@shot(');s=s[:i]+'''def boomup(c,h1,h2):
    """the pole lies above the head, in both hands"""
    a,b=np.array(h1,float),np.array(h2,float);u=nz(a-b);p,q=b-u*46,a+u*205
    spot(c,'hand:0',a);spot(c,'hand:1',b)
    for n in(0,1):
        with part(c,'boom:%d'%n) as k:
            if n==0 or k is not c:k.drawPath(tube([p,q],[4,3],4),pt('AEB4C6'))
    c.save();c.translate(*map(float,q));c.rotate(math.degrees(math.atan2(u[1],u[0]))+24);rr(c,-8,-13,74,26,13,pt('5A6078'));c.restore()
'''+s[i:];open('b1.py','w').write(s)
sub('b1.py','tenshelf','''
def tenshelf(c,t,on=None,nm='',k0=0.):
    """ten flat picture cards: symbols, not things on a shelf"""
    c.drawPaint(pt('26305E'));[rect(c,i*160,-10,80,1100,'2A3568') for i in range(12)]
    for n in range(10):
        r,i=divmod(n,5);x=300+330*i;y=528+400*r;w=0. if on is None else max(0.,1-abs(on-n)) if isinstance(on,float) else float(n==on);g=.5+.5*sin(t*1.1-n*.7)
        rr(c,x-143,y-262,302,330,26,pt(NV,.35));rr(c,x-151,y-270,302,330,26,pt(mixc(mixc('3A4A86','42549A',g),'5E74C0',w)));c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x-151,y-270,302,330),26,26),ln(mixc('6E80C4',YE,w),5+4*w))
        G(c,x,y+4,1.38);OBJ[n](c,nm) if n==9 else OBJ[n](c);c.restore();c.drawCircle(x-138,y-250,33,pt(mixc('FFFFFF',YE,w)));text(c,str(10-n),x-138,y-238,36,NV)''')
sub('b1.py','tenreal','''
def tenreal(c,t,T):
    b=wd(3,'and the first')-.1;d=wd(3,'tiny marks')-.1
    if T<d:tenshelf(c,t);T>b and None;tenmark(c,0,sm((T-b)/.5));T_(c,'TEN REAL EVENTS',t-.3 if T<b else -1,84);T_(c,'NUMBER 10 COMES FIRST',T-b,76,bg=YE)
    else:
        u=T-d;c.drawPaint(pt('39527A'));[rect(c,-20,i*150,1960,6,'334A70') for i in range(8)];rr(c,226,220,1492,800,34,pt(NV,.3));rr(c,214,206,1492,800,34,pt('F4EBD6'));screen_(c,960,590,1180,530,u,4,9,.2+u*2.4,'B8433E');label(c,'ENLARGED DRAWING',960,1004,9.,44);T_(c,'TINY MARKS ON THE GLASS',u,76,bg=YE)''')
s=open('b1.py').read();i=s.index('@shot(v(3)-.2)');s=s[:i]+'''def tenmark(c,n,w):
    r,i=divmod(n,5);x=300+330*i;y=528+400*r;w>0 and (c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x-151,y-270,302,330),26,26),ln(YE,12,w)),c.drawCircle(x-138,y-250,33,pt(YE,w)),text(c,str(10-n),x-138,y-238,36,NV))
'''+s[i:];open('b1.py','w').write(s)
sub('b3.py','shelf10','''
def shelf10(c,t,T):
    b=wd(103,'and some')-.1;d=v(104)-.1
    tenshelf(c,t+.2,None,'McCurdy');q=(T-b)/max(.1,d-b)*5;[tenmark(c,n,sm((q-i)/.5)*(1-sm((T-d)/.6))) for i,n in enumerate((1,4,5,6,7)) if T>b]
    T_(c,'TEN STORIES THAT SOUND LIKE FICTION',t-.2 if T<b else -1,64);T_(c,'SOME STILL HAVE NO ENDING',T-b if T<d else -1,74,bg=YE);T_(c,'WHICH ONE WOULD YOU HAVE BELIEVED?',T-d,64,bg=YE)''')
s=open('b3.py').read();s=s.replace('from b1 import tenshelf','from b1 import tenshelf,tenmark');open('b3.py','w').write(s)
# 2 enlarged drawings
rep('b1.py',"label(c,'A FEW MILLIMETERS WIDE',1560,800,u-1.2,46)","label(c,'TINY PITS · ENLARGED VIEW',1530,790,9.,42)")
rep('b1.py',"k=back(u/.35);lens(c,930,440,255,lambda c:(grad_(c,600,150,700,660,'D6E6EC','A3C0CE'),[pit(c,x,y,r,back((u-.25-.2*i)/.4)) for i,(x,y,r) in enumerate(((820,380,16),(1010,320,11),(960,520,20),(1080,460,9),(770,520,8)))]),k)",
 "k=sm(u/.4);G(c,925,320,1.,0);c.saveLayerAlpha(None,int(255*k));rr(c,-352,-132,720,272,22,pt(NV,.25));rr(c,-360,-140,720,272,22,pt('FFFFFF'));c.save();c.clipRect(skia.Rect.MakeXYWH(-344,-124,688,240));grad_(c,-344,-124,688,240,'D6E6EC','A3C0CE');[pit(c,x,y,r,back((u-.25-.2*i)/.4)) for i,(x,y,r) in enumerate(((-210,-40,16),(40,-66,11),(-60,40,20),(190,10,13),(280,-70,8)))];c.restore();label(c,'ENLARGED VIEW',0,134,9.,42);c.restore();c.restore()")
sub('b1.py','scar7','''
def scar7(c,t,T):
    a=wd(35,'scars');r_=ve(35)-.9;b=v(36)-.35;d=v(37)-.1;c.drawPaint(pt('4E6A6E'));[rect(c,-20,i*170,1960,7,'466064') for i in range(8)];rr(c,212,202,790,808,30,pt(NV,.28));rr(c,200,190,790,808,30,pt('F4EBD6'))
    X,Y,R=595,585,322;ringslab(c,X,Y,R,1.,sm((T-a)/.8));q=(X+R*.96*11/17*cos(-.3),Y+R*.96*11/17*sin(-.3))
    if T<d:label(c,'A SCAR FROM A FIRE',1330,330,T-a-.3,66,bg=YE);T>a+.3 and arrow(c,(1080,350),(q[0]+30,q[1]-10),NV,sm((T-a-.3)/.5),14);label(c,'1780',1330,590,T-b,150,bg=YE)
    else:u=T-d;tpaper(c,1370,600,620,560,[('May 19, 1780',66),None,('It is dark at noon.',58),('People light candles.',58),('Is it smoke?',58,None,'FFE38A','Is it smoke?',1.6)],u-.2,back(u/.35),1.2);label(c,'THE TREES: 1780',595,215,u,56);label(c,'THE OLD STORIES',1370,270,u-.3,56)
    label(c,'ENLARGED DIAGRAM · DRAWN BY US',595,990,9.,42)
    pp(c,'rs7',t,1790,1014,1.2,cl('E8ECF0','3A4666','4A3226','E9B592'),-1,curious=.6,arm=((40,-20),(1.2,.5,(76,-120)),(3.,.5,(50,-50)),(4.6,.5,(78,-116)),(d-T+t+.3,.5,(44,-30)),(d-T+t+1.6,.5,(70,-104))),head=(0.,(2.2,.5,.07),(3.6,.5,-.03),(5.4,.5,.05)));T_(c,'SOME TREES REMEMBER A FIRE',t-.2 if T<r_ else -1,70);T_(c,'TREE RINGS CAN DATE FIRE SCARS',T-r_ if T<d else -1,68);T_(c,'2007: RESEARCHERS COMPARE THE TWO',T-d,64,bg=YE)''')
rep('b2.py',"label(c,'ABOUT 5 CENTIMETERS' ,1240,900,t-.9,54)","label(c,'ENLARGED VIEW',1240,848,9.,42);label(c,'SOME REPORTED PIECES: ABOUT 5 CM ACROSS',1200,925,t-.45,46)")
# 3 the yard from the other side, the same woman gets wet
rep('b2.py',"def pot(c,x,g,s,h=","""def yardb(c,t,k=0.,wet=0.):
    \"\"\"the same yard from the other side: the house is on the right; the ground gets wet\"\"\"
    c.save();c.translate(1920,0);c.scale(-1,1);G(c,0,-40,1.1);yard5(c,t,k);c.restore();c.restore();rect(c,-20,1020,1960,80,'B87A50')
    if wet>0:rect(c,-20,712,1960,400,'7E4E36',.34*wet);[(c.drawPath(ell(x,y,w*wet,w*.13*wet),pt('A9B6BC',.75)),c.drawPath(ell(x-w*.2,y-3,w*.5*wet,w*.04*wet),pt('D3DDE0',.7))) for x,y,w in((210,850,120),(690,800,90),(1240,840,130),(1640,930,150),(860,890,110),(1560,790,80))]
def wetcl(q,k):return {a:(mixc(b,dk(b,.34),k) if a in('jac','jac2','cuff','skirt','tro') and isinstance(b,str) else b) for a,b in q.items()}
def pot(c,x,g,s,h=""")
rep('b2.py',"d=wd(50,'was red')-.2;yard5(c,t,.8);","d=wd(50,'was red')-.2;yardb(c,t,.8,sm((t-.6)/5.)*.7);")
rep('b2.py',"pp(c,'in3',t,330,1020,1.36,IND[1],1,","pp(c,'in3',t,330,1020,1.36,wetcl(IND[1],round(sm((t-.6)/5.)*7)/10),1,")
rep('b2.py',"yard5(c,u,.8);[pot(c,x,g,s,lv=1.","yardb(c,u+8,.8,1.);[pot(c,x,g,s,lv=1.")
rep('b2.py',"pp(c,'in5',u,330,1020,1.36,IND[3],1,","pp(c,'in5',u,330,1020,1.36,wetcl(IND[1],1.),1,")
# 4 hut, crate, ladder, years, small ship
sub('b3.py','hut3a','''
def hut3a(c,t,T):
    b=wd(69,'so they')-.1;u=T-b
    if u<0:
        icef(c,t,500);bay(c,*SHIP3,1.);pressr(c,150,960,560,.8);hut3(c,*HUT3,t,.62);k=sm((t-2.)/.7);an=lerp(-8,-79,k)
        def hold(c,h1,h2):
            spot(c,'hand',h1)
            with part(c,'plank') as q:q.save();q.translate(float(h1[0]),float(h1[1]));q.rotate(an);rect(q,-226,-9,470,18,'A07850');rect(q,-226,4,470,5,'7A5636');q.restore()
        with part(c,'man') as q:pp(q,'b1',t,540,914,.66,ARC[0],1,w=(0,418,0,2.),hold=hold,arm=((60,-104),(2.,.7,(70,-43))),focus=.3)
        pp(c,'b2',t,1190,922,.68,ARC[1],1,arm=((60,-60),(.6,.3,(84,-110)),(1.1,.3,(74,-80)),(1.6,.3,(84,-110)),(2.1,.3,(74,-80)),(2.8,.3,(84,-110))),focus=.3)
    else:
        icef(c,t,470,seed=3);bay(c,470,520,620,1.);pressr(c,170,780,524,.65);hut3(c,1330,960,.80,t,1.);pp(c,'b1b',u,560,1016,.98,ARC[0],-1,curious=.4,focus=.3,arm=((30,-20),(.4,.5,(96,-140))));pp(c,'b2b',u,790,1000,.94,ARC[1],-1,curious=.3,arm=((40,-30),(1.2,.5,(60,-100))));label(c,'LATER',300,1010,9.,42)
    T_(c,'FIFTEEN MEN, ONE HUT ON THE ICE',t-.2 if T<b else -1,70);T_(c,'THEY KEEP AN EYE ON THE SHIP',u,72,bg=YE);rl(c)''')
sub('b3.py','aboard3','''
def aboard3(c,t,T):
    b=wd(74,'and took')-.1;d=wd(74,'but they')-.1;B=b-T+t;icef(c,t,470,seed=5);G(c,250,486,.30);bay(c,0,0,700,1.);c.restore();S=.98;gy=1010;ry=442
    # deck people first, then the hull in front of them
    pull=sm((T-b-.3)/2.4);cy=lerp(ry+190,1046,pull);pp(c,'a1',t,1210,ry+190,S,ARC[1],-1,shade=False,focus=.5,lean=.12,arm=((60,-60),(B-.2,.4,(104,-76))));T>b-.1 and pp(c,'a3',t,1690,ry+190,S,ARC[2],-1,shade=False,curious=.5,arm=((40,-30),(1.,.5,(80,-90))))
    fill(c,poly([(900,ry),(1980,ry-10),(1980,gy+20),(1010,gy+20),(930,ry+300)]),'33384E',10,.2);rect(c,900,ry-6,1080,20,'C9C0B0');[c.drawLine((914,944,978,1006,1010)[i],ry+110+i*110,1980,ry+104+i*110,ln('2A2E42',5)) for i in range(4)];rect(c,1010,gy-70,970,96,'7A3A36');[c.drawPath(poly([(q,ry+12),(q+22,ry+12),(q+11,ry+50+(q%5)*9)]),pt('EDF4F8')) for q in range(930,1920,64)]
    lx=1700;R_=lambda j:ry+30+44*j;[c.drawLine(q,ry,q,gy,ln('C9A878',7)) for q in(lx-34,lx+34)];[c.drawLine(lx-34,R_(i),lx+34,R_(i),ln('A8885E',9)) for i in range(13)]
    if T<b-.1:
        # one rung at a time: the hands hold a rung while the body goes up, then one hand takes the next rung
        L=max(.4,(B-.5)/5);p=min(4.999,max(0.,(t-.3)/L));n=int(p);f=p-n;g_=R_(11.)-44*(n+sm(f/.55));up=2*sm((f-.6)/.35);ja=5-2*((n+1)//2)-(up if n%2==0 else 0);jb=4-2*(n//2)-(up if n%2 else 0)
        with part(c,'rung:0') as q:q is not c and [q.drawLine(lx-34,R_(i),lx+34,R_(i),ln('A8885E',9)) for i in range(13)]
        with part(c,'rung:1') as q:q is not c and [q.drawLine(lx-34,R_(i),lx+34,R_(i),ln('A8885E',9)) for i in range(13)]
        rel=lambda j:(R_(j)-g_)/S+182
        def hands(c,h1,h2):spot(c,'hand:0',h1);spot(c,'hand:1',h2)
        with part(c,'man') as q:pp(q,'a5',t,lx-30,g_,S,ARC[2],1,shade=False,focus=.5,gaze=(1,-1),hold=hands,arm=(30,rel(ja)),arm2=(24,rel(jb)))
    pressr(c,940,1960,gy+30,1.5);c.drawPath(smooth([(860,1090),(900,1040),(1010,1022),(1160,1022),(1260,1044),(1300,1090)],60),pt('F2F7FA'))
    if T>b-.1:
        e=B+2.9;c.drawPath(ell(1100,1050,86*pull,10*pull),pt(NV,.22*pull));c.drawLine(1100,ry-40,1100,cy-90,ln('C9A878',7))
        with part(c,'crate') as q:crate3(q,1100,cy,1.)
        with part(c,'ice') as q:q is not c and rect(q,960,1046,280,30,'FFFFFF')
    with part(c,'man2') as q:pp(q,'a4',t,700,gy+34,S,ARC[0],1,w=(0,266,B+2.9,B+4.3) if t>B+2.8 else None,smile=.4,curious=.5,arm=((50,-40),(B+.4,.5,(110,-150)),(B+2.4,.5,(80,-60)),(B+4.3,.5,(118,-30))),gaze=(1,-.4))
    flakes(c,t,50,130,.7);T_(c,'1933: PEOPLE CLIMB ABOARD',t-.2 if T<b else -1,72);T_(c,'THEY TAKE SOME THINGS WITH THEM',T-b if T<d else -1,66);T_(c,'BUT THE SHIP STAYS IN THE ICE',T-d,70,bg=YE);rl(c,x=300)''')
rep('b3.py',"T_(c,'ALMOST 38 YEARS WITHOUT A CREW',T-b,68,bg=YE);rl(c)","T_(c,'ALMOST 38 YEARS FROM LOSS TO LAST SIGHTING',T-b,60,bg=YE);rl(c,s='SYMBOLIC DRAWING')")
rep('b3.py',"c.drawPath(ell(1420,896,330,50),pt('A9C0D0'));bay(c,1420+7*sin(t*1.1),902+8*sin(t*1.9),470*back((T-e-.1)/.4)+1,0.,.5);arrow(c,(1420,626),(1420,690),NV,sm((T-e-.4)/.4),10)",
 "k_=sm((T-e)/.4);c.saveLayerAlpha(None,int(255*k_));rr(c,1138,668,580,282,26,pt(NV,.25));rr(c,1130,660,580,282,26,pt('FFFFFF'));c.save();c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(1144,674,552,254),18,18),True);rect(c,1140,670,560,262,'BCD3E0');rect(c,1140,860,560,80,'8FB0C4');bay(c,1420+5*sin(t*1.1),866+4*sin(t*1.9),430,0.,.5);c.restore();label(c,'THE SHIP · SYMBOL',1420,944,9.,40);c.restore();arrow(c,(1420,622),(1420,656),NV,sm((T-e-.4)/.4),10)")
# 5 coins and wagon
s=open('b3.py').read();i=s.index("        [pp(c,'vq%d'%i,t+3");j=s.index("rr(c,1300,420,400,170",i)
s=s[:i]+'''        u=T-b;[pp(c,'vq%d'%i,t+3,x,1010,1.34,co,1,curious=.6,arm=((40,-20),(4.+.6*i,.4,(84,-70)))) for i,(x,co) in enumerate(((240,NEI[2]),(520,NEI[1])))]
        def coin(c,h1,h2):
            for a in(1.05,3.35):
                if a-1.<u<a:
                    spot(c,'hand',h1)
                    with part(c,'coin') as q:q.drawCircle(float(h1[0])+9,float(h1[1])+7,12,pt('E3E6E8'));q.drawCircle(float(h1[0])+9,float(h1[1])+7,8,pt('B4BAC2'))
        table(c,960,1230,800,1010,'8A5A3E')
        for a in(1.05,3.35):
            y=649+9*1.34+1500*max(0,u-a)**2
            if a<=u and y<716:c.drawCircle(1076,y,16,pt('E3E6E8'));c.drawCircle(1076,y,11,pt('B4BAC2'))
        rr(c,1010,712,132,90,8,pt('8E99A8'));rect(c,1044,712,64,8,'3A3E4E')
        with part(c,'man') as q:pp(q,'vq9',u,900,1012,1.34,OK[0],1,shade=False,curious=.6,hold=coin,arm=((40,-10),(.25,.55,(118,-90)),(1.45,.5,(40,-10)),(2.5,.6,(118,-90)),(3.75,.5,(50,-40))))
        '''+s[j:];open('b3.py','w').write(s)
sub('b3.py','two1','''
def two1(c,t,T):
    b=wd(99,'but they')-.1;B=b-T+t;u=T-b
    def land_():sky(c,[(0,'9CC4DA'),(320,'C9DEE4'),(560,'EFE2C0')]);wavy(c,620,'C9B27A',12,.004);rect(c,-20,690,1960,460,'D9C08A')
    if u<0:
        room(c,t,'8E8A78','847F6C','5A4838',850,170);window_(c,1290,240,300,330,lambda c:(rect(c,1280,230,320,360,'BFD9E4'),wavy(c,470,'C9B27A',12,.004)));rr(c,1230,640,440,300,8,pt('6E4E38'));rect(c,1210,622,480,26,'8A6446');rr(c,1350,560,190,62,5,pt('F4EBD6'));text(c,'OFFICE',1445,605,44,'4A3A34')
        pp(c,'c1',t,560,1010,1.42,OK[0],1,sad=.5,arm=((50,-40),(.6,.5,(80,-100)),(2.2,.5,(50,-50))));pp(c,'c2',t,900,1014,1.40,OK[1],1,sad=.4,arm=((50,-40),(1.,.5,(74,-90))));label(c,'FAMILY?',730,300,T-wd(99,'they were his')+.1,80)
    else:
        land_();G(c,1370,905,1.12);[c.drawPath(ell(q,26,96,13),pt('6E5A34',.38)) for q in(-220,200)];rect(c,-330,20,650,9,'8A7446',.35);rr(c,-330,-330,640,260,12,pt('A8433E'));rect(c,-350,-352,680,30,'E0B45A');[c.drawPath(poly([(-330+i*64,-330),(-298+i*64,-330),(-298+i*64,-300),(-330+i*64,-300)]),pt('E0B45A')) for i in range(10)];text(c,'CARNIVAL',-10,-160,130,'FFF3DA')
        with part(c,'wagon') as k:[(k.drawCircle(q,-40,66,pt('5E3E2C')),k.drawCircle(q,-40,48,pt('D9C08A')),[k.drawLine(q-50*cos(a),-40-50*sin(a),q+50*cos(a),-40+50*sin(a),ln('5E3E2C',8)) for a in np.linspace(0,pi,5)[:-1]],k.drawCircle(q,-40,14,pt('5E3E2C'))) for q in(-220,200)]
        with part(c,'ground') as k:k is not c and rect(k,-330,26,650,30,'FFFFFF')
        c.restore()
        with part(c,'man') as k:pp(k,'c1b',u,400,1000,1.42,OK[0],1,smile=(.3,(.2,.4,.8)),arm=((50,-40),(.3,.5,(90,-70))))
        pp(c,'c2b',u,740,1004,1.40,OK[1],-1,smile=(.3,(.3,.4,.7)),arm=((50,-40),(.5,.5,(96,-90))))
    T_(c,'1916: TWO MEN COME FOR HIM',t-.2 if u<0 else -1,70);T_(c,'THEY ARE CARNIVAL PROMOTERS',u,70,bg=YE);rl(c)''')
rep('b3.py',"w=(0,418,0,2.),hold=hold,arm=((60,-104),(2.,.7,(70,-43))),focus=.3)","w=(0,452,0,2.),hold=hold,arm=((64,-62),(2.,.7,(70,-43))),arm2=(30,-52),focus=.3)")
rep('b3.py',"arm=((40,-10),(.25,.55,(118,-90)),(1.45,.5,(40,-10)),(2.5,.6,(118,-90)),(3.75,.5,(50,-40)))","arm=((22,-60),(.25,.55,(118,-90)),(1.45,.5,(22,-60)),(2.5,.6,(118,-90)),(3.75,.5,(50,-40)))")

s=open('b1.py').read();a="    pp(c,'so',t,520,";assert s.count(a)==1;s=s.replace(a,"    with part(c,'sound') as q:pp(q,'so',t,520,");open('b1.py','w').write(s)
rep('b3.py',"w=(0,452,0,2.),hold=hold,arm=((64,-62),(2.,.7,(70,-43)))","w=(0,535,0,2.),hold=hold,arm=((64,-62),(1.3,.7,(70,-43)))")
rep('b3.py',"k=sm((t-2.)/.7);an=","k=sm((t-1.3)/.7);an=")
rep('b3.py',"pp(c,'b2',t,1190,922,.68","pp(c,'b2',t,1560,922,.68")
s=open('b3.py').read();i=s.index('def aboard3(');j=s.index('@shot',i);q=s[i:j]
def r(a,b):
    global q;assert q.count(a)==1,(q.count(a),a);q=q.replace(a,b)
r("icef(c,t,470,seed=5);G(c,250,486,.30);bay(c,0,0,700,1.);c.restore();","A_=T<b-.1;icef(c,t,470,seed=9 if A_ else 5);A_ or (G(c,250,486,.30),bay(c,0,0,700,1.),c.restore());c.save();A_ and c.translate(-480,0);")
q=q.replace('1980','2600').replace('rect(c,900,ry-6,1080,20','rect(c,900,ry-6,1700,20').replace('rect(c,1010,gy-70,970,96','rect(c,1010,gy-70,1590,96').replace('range(930,1920,64)','range(930,2560,64)').replace('pressr(c,940,1960','pressr(c,940,2580')
r("    with part(c,'man2') as q:pp(","    if not A_:\n      with part(c,'man2') as q:pp(")
r("    flakes(c,t","    c.restore();flakes(c,t")
s=s[:i]+q+s[j:];open('b3.py','w').write(s)
s=open('b3.py').read();i=s.index("        L=max(.4,(B-.5)/5)");j=s.index("    pressr(c,940,2580",i)
s=s[:i]+'''        L=max(.4,(B-.5)/5)
        def st_(q):
            p=min(4.999,max(0.,(q-.3)/L));n=int(p);f=p-n;up=2*sm((f-.6)/.35);g=R_(11.)-44*(n+sm(f/.55));return g,5-2*((n+1)//2)-(up if n%2==0 else 0),4-2*(n//2)-(up if n%2 else 0),(1 if n%2==0 else 0) if f>=.55 else 0
        G0=st_(0)[0];rel=lambda q,i:(R_(st_(q)[i])-st_(q)[0])/S+182;Q=[.06*i for i in range(1,int((B+.3)/.06))]
        with part(c,'rung:0') as q:q is not c and [q.drawLine(lx-34,R_(i),lx+34,R_(i),ln('A8885E',9)) for i in range(13)]
        def hands(c,h1,h2):spot(c,'hand:0',(h1,h2)[st_(t)[3]])          # the hand that holds on while the other one moves
        c.save();c.translate(0,st_(t)[0]-G0)
        with part(c,'man') as q:pp(q,'a5',t,lx-30,G0,S,ARC[2],1,shade=False,focus=.5,gaze=(1,-1),hold=hands,arm=((30,rel(0,1)),)+tuple((x-.06,.06,(30,rel(x,1))) for x in Q),arm2=((24,rel(0,2)),)+tuple((x-.06,.06,(24,rel(x,2))) for x in Q))
        c.restore()
'''+s[j:];open('b3.py','w').write(s)
import shutil as sh_
sh_.copy('old_card.py','card.py') if __import__('os').path.exists('old_card.py') else sh_.copy('card.py','old_card.py')
rep('card.py','k=back((t-.15)/.35)','k=1.          # already on the page when it turns: calmer, and fewer light changes')
rep('card.py','e=sm((t-.2)/.4)','e=1.')
rep('b1.py',".2+u*2.4,'B8433E');label(c,'ENLARGED DRAWING'",".2+u*2.4,'B8433E');c.save();c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(376,331,1168,518),66,66),True);x=300+u*330;c.drawPath(poly([(x,320),(x+130,320),(x-70,860),(x-200,860)]),pt('FFFFFF',.26));c.restore();label(c,'ENLARGED DRAWING'")
