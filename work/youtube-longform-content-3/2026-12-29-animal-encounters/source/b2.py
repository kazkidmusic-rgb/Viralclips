from h16 import *
# ================================================================ 7 Rakus
card(ve(35)+.95,7)
from parts import part,spot
def orang_(c,*a,**k):
    with part(c,'orang') as q:return orang(q,*a,**k)
def seat7(c,x=1250,y=800):limbtree(c,x-500,x+600,y)
@shot(v(36)-.2)
def follow7(c,t,T):
    jungle(c,t,2);limbtree(c,1060,1800,560,24,tw=58,g=1000);c.drawPath(poly(spline([(1346,-20),(1356,180),(1346,372),(1352,540)],20),False),ln('5E6A3A',9));orang(c,1430,556,.72,t,-1,hand=(48+3*sin(t*.8),-13),hand2=(46,-118))
    pp(c,'fo1',t,430,1010,1.34,RES7[0],1,focus=.6,hold=binoc,arm=((40,-30),(.7,.6,(66,-148)),(5.,.5,(60,-90)),(6.2,.5,(66,-148))),arm2=(56,-60),gaze=(1,-.3));pp(c,'fo2',t,760,1040,1.30,RES7[1],1,curious=.7,arm=((50,-50),(2.,.6,(110,-140)),(4.5,.6,(56,-60))),gaze=(1,-.4))
    k=back((T-wd(36,'named'))/.4);k>0 and (rr(c,1310,620,240,2,1,pt(NV,0)),label(c,'RAKUS',1420,660,T-wd(36,'named'),56,bg=YE));T_(c,'SUMATRA · JUNE 2022',t+1,76);rl(c)
@shot(v(37)-.2)
def wound7(c,t,T):jungle(c,t,3,1010);seat7(c);orang_(c,1200,790,1.75,t,1,hand=(48+2*sin(t*.7),-13),wound=1.);T_(c,'A WOUND ON HIS FACE',t-.15,78,bg=YE);rl(c,300)
LI=(1560,360)
def pick_(t,a,x=1200,y=790,s=1.75):
    """hand positions for picking leaves, starting at a"""
    k=[(0.,(48,-13)),(a,(48,-13)),(a+.9,(76,-108)),(a+1.5,(76,-104)),(a+2.4,(30,-76)),(a+3.0,(28,-76)),(a+3.8,(76,-95)),(a+4.4,(76,-95)),(a+5.3,(30,-76))]
    for (p,A),(q,B) in zip(k,k[1:]):
        if t<q:e=sm((t-p)/max(.01,q-p));return (lerp(A[0],B[0],e),lerp(A[1],B[1],e))
    return k[-1][1]
@shot(v(38)-.2)
def pick7(c,t,T):
    b=wd(38,'and started')-.1;jungle(c,t,3,1010);seat7(c);liana(c,1520,330,1.5,t,8);h=pick_(t,.8);p=orang_(c,1200,790,1.75,t,1,hand=h,hand2=(58,-14),wound=1.,chew=sm((T-b)/.5));lf=(1.7<t<3.6)or(4.9<t<6.4)
    for i,(t0,t1) in enumerate(((1.7,3.6),(5.,6.5))):          # the same two leaves: first on the stem, then in the hand, then in the mouth
        q0=(1200+1.75*CM*85,790+1.75*CM*(-110+9*i))
        if t<t0:c.drawLine(q0[0]+30,q0[1]-12,q0[0]-4,q0[1],ln('6E7A3E',4));leaf(c,*q0,.62,-25,'5E9A4A')
        elif t<t1:u_=sm((t-t1+.5)/.5);leaf(c,1200+1.75*CM*(p[0]+9),790+1.75*CM*(p[1]-6),.62*(1-.8*u_),-25,'5E9A4A')
    T_(c,'THREE DAYS LATER',t-.15 if T<b else -1,78);T_(c,'HE CHEWS THE LEAVES',T-b,78,bg=YE);rl(c,300)
@shot(v(39)-.2)
def juice7(c,t,T):
    b=wd(39,'and he kept')-.1;jungle(c,t,3,1010);seat7(c);liana(c,1520,330,1.5,t,6);q=sin(t*2.1);h=(lerp(34,18.4+1.2*q,sm((t-.4)/.9)),lerp(-50,-75+1.4*q,sm((t-.4)/.9)));orang_(c,1200,790,1.75,t,1,hand=h,hand2=(58,-14),wound=1.,chew=.8);T_(c,'HE PUTS THE JUICE ON THE WOUND',t-.15 if T<b else -1,70);T_(c,'FOR SEVERAL MINUTES',T-b,78,bg=YE);rl(c,300)
@shot(v(40)-.2)
def cover7(c,t,T):
    jungle(c,t,3,1010);seat7(c);liana(c,1520,330,1.5,t,6);a=sm((t-.2)/.7);z=sm((t-1.7)/.8);h=(lerp(lerp(30,18.4,a),48,z),lerp(lerp(-60,-75,a),-13,z));orang_(c,1200,790,1.75,t,1,hand=h,hand2=(58,-14),wound=1.,cover=sm((t-.9)/.4));T_(c,'THEN THE CHEWED LEAVES',t-.15,76,bg=YE);rl(c,300)
@shot(v(41)-.2)
def five7(c,t,T):
    jungle(c,t,3,1010);seat7(c);orang_(c,1200,790,1.75,t+3,1,hand=(48+2*sin(t*.9),-13));b=wd(41,'it had')-.1
    for i in range(5):
        k=back((t-.15-.2*i)/.3)
        if k>0:G(c,250+i*130,300,k);rr(c,-52,-52,104,104,14,pt('FFFFFF'));rect(c,-52,-52,104,24,RD);text(c,str(i+1),0,40,62,NV);c.restore()
    T_(c,'FIVE DAYS LATER: CLOSED',t-.15,76,bg=YE);rl(c,300)
@shot(v(42)-.2)
def prove7(c,t,T):
    b=wd(42,'or that')-.1;jungle(c,t,5);pp(c,'pr1',t,330,1010,1.36,RES7[0],1,focus=.5,hold=hk(clipb(''),1),arm=((60,-60),(1.5,.4,(70,-70))));pp(c,'pr2',t,1590,1020,1.36,RES7[1],-1,curious=.8,arm=((50,-40),(1.,.6,(64,-130)),(3.8,.6,(50,-50))))
    for i,(s,z) in enumerate((('DID THE PLANT HEAL HIM?',t-.5),('DID HE KNOW?',T-b))):
        k=back(z/.35)
        if k>0:G(c,960,390+i*230,k);rr(c,-400,-92,800,184,30,pt('FFFFFF'));text(c,s,-60,22,58,NV);question(c,320,0,130,1);c.restore()
    T_(c,"NOBODY CAN PROVE IT",t-.15,76);rl(c)
@shot(v(43)-.2)
def first7(c,t,T):
    jungle(c,t,2);limbtree(c,1060,1800,560,24,tw=58,g=1000);c.drawPath(poly(spline([(1346,-20),(1356,180),(1346,372),(1352,540)],20),False),ln('5E6A3A',9));orang(c,1430,556,.72,t,-1,hand=(48+3*sin(t*.8),-13),hand2=(46,-118));L=[('A WILD ANIMAL',wd(43,'a wild')),('A WOUND',wd(43,'a wound')),('A PLANT WITH ACTIVE SUBSTANCES',wd(43,'a plant'))]
    for i,(s,a) in enumerate(L):
        k=back((T-a)/.35)
        if k>0:w=font(56).measureText(s)+150;G(c,190,330+i*150,k);rr(c,0,-54,w,108,24,pt('FFFFFF'));check(c,62,0,24,1);text(c,s,112,20,56,NV,al='l');c.restore()
    pp(c,'fi1',t,1240,1050,1.10,RES7[0],1,focus=.5,smile=.5,hold=binoc,arm=((60,-140),(4.,.6,(56,-70)),(7.,.6,(60,-140))),arm2=(56,-60),gaze=(1,-.3));T_(c,'FIRST DOCUMENTED CASE',T-wd(43,'the first')+.1,80,bg=YE);rl(c)
# ================================================================ 6 Delta and Dawn. Upstream is to the right in every picture
card(ve(43)+.95,6)
M6=lambda:Mp(-122.02,38.07,620.,960,560)
def route_(c,m,k,back_=False):
    P_=[m(*q) for q in RT6];q=spline(np.array([(m(-122.75,37.66)),(m(-122.55,37.79))]+P_),80);n=max(2,int(80*min(1,max(0,k))));c.drawPath(poly(q[:n],False),ln_('FFFFFF',9,(22,16)));p,o=q[n-1],q[max(0,n-3)];return p,math.degrees(math.atan2(p[1]-o[1],p[0]-o[0]))
def places6(c,m,port=False):
    x,y=m(-122.478,37.82);c.drawCircle(x,y,13,pt(RD));label(c,'GOLDEN GATE BRIDGE',x-250,y+50,9.,40);label(c,'SAN FRANCISCO BAY',m(-122.1,37.62)[0]+230,m(-122.1,37.62)[1],9.,40);label(c,'SIMPLIFIED MAP',300,1010,9.,38)
    if port:x,y=m(-121.56,38.55);c.drawCircle(x,y,13,pt(RD));label(c,'PORT OF SACRAMENTO',x-280,y+40,9.,40)
def two_(c,p,r,t,k=1.):humptop(c,p[0],p[1],110*k,r,t);humptop(c,p[0]-46*cos(math.radians(r))-26*sin(math.radians(r)),p[1]-46*sin(math.radians(r))+34*cos(math.radians(r)),56*k,r,t+1)
@shot(v(44)-.2)
def bay6a(c,t,T):m=M6();bay6(c,m,t);places6(c,m);p,r=route_(c,m,.05+.40*sm(t/5.6));two_(c,p,r,t);T_(c,'CALIFORNIA · MAY 2007',t+1 if T<wd(44,'and kept')-.1 else -1,72);T_(c,'TWO WHALES KEEP GOING',T-wd(44,'and kept')+.1,72,bg=YE)
@shot(v(45)-.2)
def names6(c,t,T):
    aerial6(c,t);x=960+24*t;b=wd(45,'nicknamed')-.1;humptop(c,x,465,640,-2+1.5*sin(t*.7),t);humptop(c,x-120,775,320,-2+2*sin(t*.8+1),t+1);label(c,'DELTA, THE MOTHER',x-250,330,T-b+.2,50,bg=YE);label(c,'DAWN, THE CALF',x-470,790,T-b-.4,50,bg=YE);T_(c,'A MOTHER AND HER CALF',t-.15,78);rl(c)
@shot(v(46)-.2)
def port6(c,t,T):
    b=wd(46,'about')-.1;m=M6();bay6(c,m,t);places6(c,m,True);k=lerp(.45,1.,sm(t/4.2));p,r=route_(c,m,k);z_=t-4.;z_>0 and [c.drawCircle(p[0],p[1],40+110*((z_*.6+q)%1),ln('FFFFFF',9,.85*(1-(z_*.6+q)%1))) for q in(0,.5)];two_(c,p,r,t)
    label(c,'133 KM',560,420,T-b,96,bg=YE);T_(c,'WITHIN A WEEK: SACRAMENTO',t-.15 if T<b else -1,72);T_(c,'FAR FROM THE OCEAN',T-b,78)
@shot(v(47)-.2)
def fresh6(c,t,T):
    b=wd(47,'and day')-.1;river6(c,t);sk=sm((T-b)/2.6);x,y,u=whaleback(c,860+10*t,800,60,t,1,14.,sk);X,Y_,U=whaleback(c,560+10*t,880,60,t,1,7.,sk,1.3);blow_(c,x-60,y-10,1.,(t*.42)%1.6);T_(c,'FRESH WATER',t+1 if T<b+.6 else -1,84);T_(c,'THEIR SKIN GETS WORSE DAY BY DAY',T-b-.6,68,bg=YE);rl(c)
@shot(v(48)-.2)
def sound6(c,t,T):
    b=wd(48,'and that')-.1;aerial6(c,t);rescue(c,1500,420,.85,t,-1,True);rescue(c,1530,740,.85,t+1,-1,True,'3E8FC9');[echo(c,x-150,y,((t*.34)+.5*i)%1,460,'FFFFFF',10,3,150,210) for i,(x,y) in enumerate(((1500,420),(1530,740)))];humptop(c,560+8*sin(t*.6),460,640,-3+2*sin(t*.5),t,.7);humptop(c,470+8*sin(t*.7),775,320,-3+2*sin(t*.6),t+1,.7);T_(c,'SOUNDS UNDER WATER',t-.15 if T<b else -1,78);T_(c,'NOT A RELIABLE WAY TO MOVE THEM',T-b,66,bg=YE);rl(c,300)
@shot(v(49)-.2)
def spray6(c,t,T):
    b=wd(49,'and they gave')-.1;u=T-b;river6(c,t);rescue(c,1560,790,1.05,t,-1)
    if u<0:
        X0,Y0=1440,724
        for i in range(26):q=((t*.9+i/26)%1);c.drawCircle(X0-560*q+6*sin(i*5),Y0-250*q+470*q*q-40*q,(7+16*q),pt('E9F6FA',.75*(1-.6*q)))
        c.drawLine(1470,740,1432,718,ln('3E4654',14));[c.drawPath(ell(880+20*sin(i*2),906+6*i,120+30*((t*.8+i/3)%1),10),ln('F2F8FA',5,.6)) for i in range(3)]
        whaleback(c,620,820,60,t,1,14.,.7);whaleback(c,330,890,60,t,1,7.,.7,1.3)
    else:
        whaleback(c,620,820,60,t,1,14.,.7);whaleback(c,330,890,60,t,1,7.,.7,1.3);k=back(u/.35);G(c,1010,430,k);rr(c,-190,-110,390,240,20,pt(NV,.25));rr(c,-200,-120,390,240,20,pt('F4F6F8'));rect(c,-200,-120,390,56,'3E9A7A');text(c,'MEDICINE',-5,-76,46,'FFFFFF');text(c,'ANTIBIOTICS',-5,20,54,'3A4256');text(c,'GIVEN WITH A DART',-5,84,34,'5E6678');c.restore()
    T_(c,'WATER AND BOATS',t+1 if u<0 else -1,78);T_(c,'AND ANTIBIOTICS',u,78,bg=YE);rl(c)
@shot(v(50)-.2)
def turn6(c,t,T):
    b=wd(50,'the pair')-.1;d=wd(50,'into water')-.1;aerial6(c,t);k=sm((T-d)/1.6);k>0 and grad_h(c,k);x=1250-34*t;humptop(c,x,460,640,180+2*sin(t*.5),t,.7);humptop(c,x+110,775,320,180+2*sin(t*.6),t+1,.7);T_(c,'AFTER 11 DAYS OF OBSERVATIONS',t-.15 if T<b else -1,66);T_(c,'THEY SWIM DOWNSTREAM' if T<d else 'INTO SALTIER WATER',T-b if T<d else T-d,76,bg=YE);rl(c)
def grad_h(c,k):c.save();c.clipRect(skia.Rect.MakeLTRB(-20,250,1100,866));c.drawRect(skia.Rect.MakeLTRB(-20,250,1100,866),skia.Paint(Shader=skia.GradientShader.MakeLinear([skia.Point(0,0),skia.Point(1100,0)],[col('2E7AA8',.75*k),col('2E7AA8',0)])));c.restore()
@shot(v(51)-.2)
def better6(c,t,T):
    river6(c,t,.6);sk=.8-.6*sm((t-.5)/2.);x,y,u=whaleback(c,1000-22*t,800,60,t,-1,14.,sk);whaleback(c,1330-22*t,880,60,t,-1,7.,sk,1.3);T_(c,'ONE DAY LATER: BETTER SKIN',t-.15,72,bg=YE);rl(c)
def gate6(c,t,x=1180):
    """the strait with a red suspension bridge, simplified"""
    sky(c,[(0,'E8B48E'),(230,'F0CDA4'),(440,'F8E6C2')]);clouds(c,t,8,90,'FBEFD8',n=4,s0=130);wavy(c,560,'8E9A7A',40,.004,2.);rect(c,-20,612,1960,500,'5E94AE');k='B5483E';[rect(c,q,250,34,400,k) for q in(520,1330)];[rect(c,q-8,250+i*90,50,14,k) for q in(520,1330) for i in range(4)];rect(c,-20,540,1960,18,k);c.drawPath(poly([(537+i*(810/30),260+270*(1-(2*i/30-1)**2)) for i in range(31)],False),ln(k,7));c.drawPath(poly([(-20,520),(200,430),(537,260)],False),ln(k,7));c.drawPath(poly([(1347,260),(1650,420),(1940,520)],False),ln(k,7));[c.drawLine(537+i*54,260+270*(1-(2*i/15-1)**2),537+i*54,540,ln(k,3)) for i in range(16)]
    [c.drawPath(ell((i*283-t*16)%2050-60,660+(i*61)%340,76+20*(i%3),5),pt('F4DDBC',.45)) for i in range(26)]
@shot(v(52)-.2)
def ocean6(c,t,T):gate6(c,t);x,y,u=whaleback(c,1050-46*t,830,46,t,-1,14.,.2);whaleback(c,1330-46*t,900,46,t,-1,7.,.2,1.3);blow_(c,x,y-6,.8,(t*.42)%1.6);T_(c,'ALL THE WAY TO THE OCEAN',t-.15,76,bg=YE);rl(c)
@shot(v(53)-.2)
def why6(c,t,T):
    b=wd(53,'and nobody')-.1;gate6(c,t+4);rescue(c,330,800,.9,t,-1);rescue(c,860,900,.9,t+1,-1,h='3E8FC9');whaleback(c,1450-8*t,760,16,t,-1,14.);k=back((T-b)/.35);question(c,1450,470,240,k);T_(c,'EVERYBODY TRIED TO HELP',t-.15 if T<b else -1,76);T_(c,'WHY DID THEY FINALLY GO?',T-b,76,bg=YE);rl(c)
# ================================================================ 5 Nils Olav
card(ve(53)+.95,5)
@shot(v(54)-.2)
def edin5(c,t,T):
    b=wd(54,'and one')-.1;u=T-b
    if u<0:castle5(c,t);rect(c,-20,760,1960,400,'B9B2A6');[c.drawLine(-20,800+50*i,1940,800+50*i,ln('AAA296',4)) for i in range(6)];[pp(c,'gu%d'%i,t,120+i*270,1010,1.30,GUARD,1,w=(0,560,0.,5.5),arm=None) for i in range(4)];T_(c,'EDINBURGH · 1961',t+1,80)
    else:zoo5(c,t);[penguin(c,x,g,.74,t+i,1 if i%2 else -1,'king') for i,(x,g) in enumerate(((760,830),(1010,800),(1290,850)))];wall5(c,930);pp(c,'of1',u,-113,1050,1.36,OFF5,1,w=(0,389.5,.1,2.6),curious=.7);T_(c,'AN OFFICER VISITS THE ZOO',u,76,bg=YE)
    rl(c)
@shot(v(55)-.2)
def notice5(c,t,T):
    b=wd(55,'how the')-.1;u=T-b
    if u<0:zoo5(c,t);[penguin(c,x+60*t,g,.74,t+i,1,'king',wk=t*7.+i) for i,(x,g) in enumerate(((760,830),(1010,800),(1290,850)))];wall5(c,930);pp(c,'of2',t,417,1050,1.36,OFF5,1,awe=(0.,(1.2,.5,.6)),smile=.7,arm=((50,-40),(1.4,.6,(60,-140))));T_(c,'HIS NAME WAS NILS',t-.15,78)
    else:rhythm5(c,u);T_(c,'THE SAME STEP?',u,84,bg=YE)
    rl(c)
def rhythm5(c,t):
    ph=t*5.2;rect(c,-20,-20,980,1140,'AFC4D2');rect(c,960,-20,980,1140,'C9DCE2');rect(c,-20,900,980,240,'B0A898');rect(c,960,900,980,240,'C6CED0');boots(c,430,930,1.05,ph)
    G(c,1400+10*sin(ph),925,1.,3.*sin(ph))
    for d in(1,-1):u=sin(ph+(0 if d>0 else pi));l=max(0,cos(ph+(0 if d>0 else pi)))*40;fx=d*74+u*56;c.save();c.translate(fx,-l);c.rotate(-l*.2);fill(c,smooth([(-64,-14),(-30,-66),(30,-60),(96,-30),(150,-6),(60,4),(-60,4)],50),'3A3640' if d<0 else '4A4650',7,.2);[c.drawLine(96,-24+i*10,142,-10+i*6,ln('23202A',5)) for i in(0,1)];c.restore()
    c.translate(0,-46);fill(c,smooth([(-190,-50),(-300,-420),(-300,-1100),(330,-1100),(330,-420),(200,-50),(0,-24)],90),'56647E',0,0);c.drawPath(smooth([(-70,-34),(-160,-420),(-120,-1100),(330,-1100),(330,-420),(200,-50),(60,-26)],90),pt('F6F3EA'));c.restore();rect(c,954,-20,12,1140,'F4EBD6')
@shot(v(56)-.2)
def adopt5(c,t,T):
    b=wd(56,'to adopt')-.1;zoo5(c,t,sign=None);penguin(c,1010,900,1.0,t,-1,'king',look=6*sin(t));wall5(c,960);pp(c,'of3',t,480,1050,1.36,OFF5,1,smile=.7,arm=((60,-60),(1.,.5,(86,-86))),hold=hk(lambda c:(rect(c,-4,-64,84,104,'FFFDF4'),text(c,'ADOPTION',38,-36,18,NV),[rect(c,8,-20+i*14,60-(i%2)*14,5,'8E99B4') for i in range(3)]),1));pp(c,'zk5',t,1560,1050,1.36,KEEP[1],-1,smile=.6,arm=((44,-30),(b-T+t,.5,(84,-90))));label(c,'MASCOT',1010,560,T-b-.4,60,bg=YE);T_(c,"1972: THE GUARD ADOPTS A PENGUIN",t-.15,66);rl(c)
@shot(v(57)-.2)
def named5(c,t,T):zoo5(c,t,sign=None);penguin(c,960,870,1.5,t,1,'king',look=5*sin(t*.9));wall5(c,950);nameplate(c,960,975,1.25,'NILS OLAV','KING PENGUIN',t/.35);T_(c,'A REMARKABLE CAREER BEGINS',T-wd(57,'and that')+.1,72,bg=YE);rl(c,1690,1022)
@shot(v(58)-.2)
def promo5(c,t,T):
    a,b=wd(58,'was promoted')-.1,wd(58,'and promoted')-.1;zoo5(c,t,sign=None);S_=[(620,900),(960,790),(1300,680)]
    for i,(x,y) in enumerate(S_):rect(c,x-170,y,340,400,('A9A294','B9B2A4','C9C2B4')[i]);rect(c,x-170,y,340,16,'E3DCCB')
    q=sm((T-a)/.8)+sm((T-b)/.8);n=min(1,int(q));e=q-n;x=lerp(S_[n][0],S_[n+1][0],e);y=lerp(S_[n][1],S_[n+1][1],sm(min(1,e*2)))-34*sin(pi*min(1,e*2)*1.) if 0<e<1 else S_[n][1] if e<=0 else S_[n+1][1];penguin(c,x,y,1.05,t,1,'king',wk=t*8. if 0<e<1 else 0.);wall5(c,1010) if 0 else None;T_(c,'PROMOTED, AND PROMOTED AGAIN',T-a,70,bg=YE);label(c,'STEPS ARE OUR SYMBOL FOR HIS RANKS',960,1022,9.,38);rl(c,1690,1022)
@shot(v(59)-.2)
def next5(c,t,T):
    b=wd(59,'the title')-.1;zoo5(c,t,sign=None);k=sm((T-b)/1.6);penguin(c,700-260*k,870,1.25,t,-1 if k>.02 else 1,'king',wk=t*7. if 0<k<1 else 0.);x=lerp(1500,960,sm((T-b+.3)/1.7));penguin(c,x,870,1.25,t+1,-1,'king',wk=t*7. if x>962 and T>b-.3 else 0.);wall5(c,950);nameplate(c,960,978,1.2,'NILS OLAV','THE NAME GOES ON');T_(c,'THE TITLE PASSES ON',t-.15,78,bg=YE);rl(c,1690,1022)
@shot(v(60)-.2)
def third5(c,t,T):
    b=wd(60,'became')-.1;zoo5(c,t,sign=None);[(penguin(c,q,880,1.15,t+i*1.3,1,'king',look=4*sin(t+i)),) for i,q in enumerate((520,960,1400)) if t>.1+.55*i];wall5(c,950);[nameplate(c,q,1000,.80,'NILS OLAV'+('',' II',' III')[i],'',(t-.1-.55*i)/.35) for i,q in enumerate((520,960,1400))];T_(c,'2023: THE THIRD NILS OLAV',t-.15 if T<b else -1,72);T_(c,'SIR NILS OLAV III, MAJOR GENERAL',T-b,64,bg=YE);rl(c,1660,420)
@shot(v(61)-.2)
def army5(c,t,T):castle5(c,t);rect(c,-20,700,1960,400,'9CB884');[c.drawPath(ell((i*331)%1920,740+(i*83)%300,110,6),pt('8EAA76')) for i in range(14)];penguin(c,860,960,1.5,t,1,'king',look=8*sin(t*.7));T_(c,'NO ARMY IS WAITING FOR HIM',t-.15,74,bg=YE);rl(c)
# ================================================================ 4 crows
card(ve(61)+.95,4)
@shot(v(62)-.2)
def catch4(c,t,T):
    b=wd(62,'and went')-.1;lawn(c,t);pp(c,'ca2',t,420,1010,1.34,RES4[1],1,curious=.5,arm=((50,-40),(1.,.5,(70,-80))));pmask(c,'ca1',t,760,1020,1.36,WALKA,1,arm=((60,-160),(.9,.5,(56,-70)),(b-T+t,.5,(100,-110))),hold=net4 if T>b else None);[crow(c,x,g,1.15,t+i,f,peck=22*max(0,sin(t*2.+i*2))) for i,(x,g,f) in enumerate(((1290,960,-1),(1500,930,1),(1700,990,-1)))];T_(c,'NEAR SEATTLE',t+1 if T<b else -1,80);T_(c,'A MASK, AND A FEW CROWS TO CATCH',T-b,66,bg=YE);rl(c,300) if 0 else rl(c)
def net4(c,h1,h2):a=np.array(h1,float);c.drawLine(float(a[0]-60),float(a[1]+50),float(a[0]+110),float(a[1]-70),ln('8A6A4A',7));G(c,a[0]+140,a[1]-92,1,-35);c.drawPath(smooth([(-6,-44),(40,-30),(84,0),(40,30),(-6,44)],40),pt('E9EDF1',.55));[c.drawLine(-4,-34+i*17,70-abs(i-2)*14,-20+i*10,ln('9AA6B4',2)) for i in range(5)];c.drawPath(ell(0,0,10,46),ln('6A7486',6));c.restore()
@shot(v(63)-.2)
def bands4(c,t,T):
    a,b=wd(63,'put bands')-.1,wd(63,'and let')-.1;u=T-a
    if u<0:
        c.drawPaint(pt('CFDDC0'));[c.drawPath(poly(spline([(-20,y),(500,y+30*sin(y)),(1100,y-30),(1960,y+20)],30),False),ln('E9EEDC',26)) for y in(300,620,900)];[rect(c,x,-20,22,1140,'E9EEDC') for x in(420,1010,1580)];P_=[(250,460),(720,300 if 0 else 420),(1290,480),(760,790),(1600,760)]
        for i,(x,y) in enumerate(P_):k=back((t-.4-.35*i)/.35);k>0 and (c.drawCircle(x,y,78*k,pt('FFFFFF')),crow(c,x-6,y+44,.95*k,t+i,1),label(c,'PLACE %d'%(i+1),x,y+116,t-.6-.35*i,40))
        label(c,'7 TO 15 BIRDS IN EACH PLACE',960,980,t-2.3,56,bg=YE);T_(c,'FIVE PLACES',t-.15,84);label(c,'SCHEMATIC',1720,1010,9.,38)
    else:fl=T-b;c.save();cam_(c,2.7,1230,905,960,760);lawn(c,t);(crow(c,1230,975,1.33,t,1,bandk='E0453A') if fl<.2 else crowfly(c,1230+190*(fl-.2),924-122*(fl-.2),1.19,t,1,r=-14));c.restore();label(c,'CLOSE-UP',300,1010,9.,42);fl<.2 and arrow(c,(1200,800),(1040,900),YE,sm((u-.3)/.4),13);T_(c,'BANDS ON THEIR LEGS',u if fl<0 else -1,78);T_(c,'AND FREE AGAIN',fl,84,bg=YE);rl(c)
def walk4(c,t,cols,key,x0=150,w=700,D=5.,s=1.30,g=1020):return pmask(c,key,t,x0,g,s,cols,1,w=(0,w,.1,D),arm=None)
@shot(v(64)-.2)
def walk4a(c,t,T):lawn(c,t);P_=bigtree(c,1440,870,.92,t);[crow(c,*P_[i],1.15,t+i,-1) for i in(1,3,6)];walk4(c,t,WALKA,'wa');T_(c,'THE MASK GOES FOR A WALK',t-.15,76,bg=YE);rl(c)
@shot(v(65)-.2)
def scold4(c,t,T):
    b=wd(65,'and they could')-.1;u=T-b;c.save();u<0 or (c.translate(1920,0),c.scale(-1,1));lawn(c,t+5);P_=bigtree(c,1440,870,.92,t)
    if u<0:[crow(c,*P_[i],1.15,t+i,-1,caw=1.,bandk='E0453A') for i in(1,3,6)];crowfly(c,1130-30*t,470+20*sin(t*2),1.,t,-1);[echo(c,P_[i][0]-60,P_[i][1]-60,(t*.7+i*.3)%1,170,'FFFFFF',8,2,120,240) for i in(1,3,6)];walk4(c,t,WALKA,'sc1',852,190,4.);c.restore();T_(c,'THEY SCOLD RIGHT AWAY',t-.15,78,bg=YE)
    else:[crow(c,*P_[i],1.15,t+i,-1,bandk='E0453A',look=6*sin(t+i)) for i in(1,3,6)];walk4(c,u,WALKB,'sc2',-60,620,4.);c.restore();T_(c,'ANOTHER MASK: QUIET',u,80)
    rl(c)
@shot(v(66)-.2)
def others4(c,t,T):
    lawn(c,t+9);P_=bigtree(c,1440,870,.92,t);[crow(c,*P_[i],1.15,t+i,-1,caw=1. if i!=7 else 0,bandk='E0453A' if i in(1,3) else None) for i in(0,1,3,4,6,7)];[echo(c,P_[i][0]-60,P_[i][1]-60,(t*.7+i*.3)%1,170,'FFFFFF',8,2,120,240) for i in(0,1,3,6)];walk4(c,t,WALKA,'ot',360,420,4.);T_(c,'CROWS WITHOUT A BAND JOIN IN',t-.15,70,bg=YE);[c.drawPath(ell(P_[i][0],P_[i][1]-42,74,70),ln(YE,7,sm((t-.8)/.4))) for i in(0,4,6)];rl(c)
@shot(v(67)-.2)
def young4(c,t,T):
    b=wd(67,'and later')-.1;u=T-b;c.save();u<0 and (c.translate(1920,0),c.scale(-1,1));lawn(c,t+12)
    if u<0:limbtree(c,880,1925,640,34,'5E4A40',tw=80,g=1010);crow(c,1180,632,2.6,t,-1,caw=1.);crow(c,1560,634,2.0,t+1,-1,look=-8);echo(c,1050,470,(t*.7)%1,240,'FFFFFF',9,2,120,240);walk4(c,t,WALKA,'yo1',150,360,3.6,.5,800);c.restore();label(c,'PARENT',720,730,9.,46);label(c,'YOUNG CROW',360,730,9.,46);T_(c,'LEARNED FROM THEIR PARENTS',t-.15,72)
    else:limbtree(c,880,1925,640,34,'5E4A40',tw=80,g=1010);crow(c,1300,632,2.3,t+1,-1,caw=1.);echo(c,1180,490,(t*.7)%1,240,'FFFFFF',9,2,120,240);walk4(c,u,WALKA,'yo2',150,360,3.6,.5,800);c.restore();label(c,'A YEAR OF ITS OWN' if 0 else 'NOW ON ITS OWN',1310,730,9.,46);T_(c,'LATER THEY DO IT THEMSELVES',u,72,bg=YE)
    rl(c)
@shot(v(68)-.2)
def spread4(c,t,T):
    b=wd(68,'and it reached')-.1;u=T-b;c.drawPaint(pt('CFDDC0'));[c.drawPath(poly(spline([(-20,y),(500,y+24*sin(y)),(1100,y-26),(1960,y+20)],30),False),ln('E9EEDC',26)) for y in(260,560,900)];[rect(c,x,-20,22,1140,'E9EEDC') for x in(300,1130,1640)]
    if u<0:
        for i,(s,h) in enumerate((('AT THE START',200),('FIVE YEARS LATER',400))):q=sm((t-.6-1.1*i)/.9);rect(c,640+i*420,860-h*q,240,h*q,('5E7A9A','E08A3E')[i]);label(c,s,760+i*420,920,9.,44);q>.9 and text(c,('1x','2x')[i],760+i*420,840-h,72,NV)
        T_(c,'SCOLDING: TWICE AS FREQUENT',t-.15,70,bg=YE)
    else:
        o=(620,600);c.drawCircle(*o,24,pt(RD));label(c,'STARTING POINT',o[0],o[1]+70,9.,44);P_=[(760,470),(560,430),(850,690),(980,520),(1130,566),(430,500),(1290,470),(1420,600)];[(lambda k:k>0 and crow(c,x,y-16*max(0,sin(t*3.1+i*1.9)),.8*back(k),t+i,-1 if x>620 else 1,caw=1. if i!=3 else 0))((u-.3-.22*i)/.3) for i,(x,y) in enumerate(P_)];q=sm((u-1.2)/1.);c.drawLine(o[0],o[1],lerp(o[0],1420,q),600,ln_(RD,9,(22,16)));label(c,'AT LEAST 1.2 KM',1060,790,u-1.9,72,bg=YE);T_(c,'AND FARTHER AWAY',u,80)
    label(c,'SCHEMATIC · AT THE STUDIED SITE',420,1010,9.,38)
@shot(v(69)-.2)
def never4(c,t,T):
    c.save();c.translate(1920,0);c.scale(-1,1);lawn(c,t+16);P_=bigtree(c,1440,870,.92,t);[crow(c,*P_[i],1.15,t+i,-1,caw=1. if i not in(2,7) else 0,look=4*sin(t+i)) for i in range(8)];[crow(c,x,g,1.05,t+x,-1,caw=1.) for x,g in((1080,960),)];walk4(c,t,WALKA,'ne',260,440,4.);c.restore();T_(c,'EVEN CROWS THAT WERE NEVER CAUGHT',t-.15,64,bg=YE);rl(c)
