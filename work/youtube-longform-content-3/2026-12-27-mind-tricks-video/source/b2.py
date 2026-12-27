from w import *
NI='1F2A5C'
def night(c,t):c.drawPaint(pt(NI));[c.drawCircle(120+i*210+(j%2)*105,120+j*170,4,pt('FFFFFF',.10)) for i in range(9) for j in range(6)]
def fr_(t):return int(round(t*24))
def panel(c,x,y,w,h,k=1.,bg='FFFDF6'):
    if k>0:c.save();c.translate(x,y);c.scale(k,k);rr(c,-w/2+10,-h/2+14,w,h,28,pt(NV,.2));rr(c,-w/2,-h/2,w,h,28,pt(bg));c.restore()
# ================================================================ 7 flash lag
card(ve(45)+.45,7)
@shot(v(46)-.2)
def marker(c,t,T):
    night(c,t);y=560;c.drawLine(200,y+80,1720,y+80,ln('FFFFFF',3,.18));x,u=flash(c,fr_(t),y) if T>v(47)-.2 else (0,0)
    if T<=v(47)-.2:
        n=fr_(t);u=n%FLN-FLK;c.save();c.clipRect(skia.Rect.MakeXYWH(200,y-190,1520,400));rr(c,FLX+30*u-20,y+6,40,150,12,pt(CY));c.restore()
    label(c,'WATCH THE MOVING MARKER',860,130,t-.4,72)
    if T>v(47):label(c,'A SHORT FLASH APPEARS ABOVE IT',860,960,T-v(47),66,bg=YE)
@shot(v(48)-.2)
def where(c,t,T):
    night(c,t);flash(c,fr_(t),560);c.drawLine(200,640,1720,640,ln('FFFFFF',3,.18));ask(c,'WHERE ARE THEY AT THE FLASH?',860,130,T,v(48),ve(48)+5.,76)
@shot(v(49)-.2)
def aligned(c,t,T):
    night(c,t);b=wd(49,'even when')-.1;y=560;guide(c,'ga',t,330,at=(1.4,b-T+t+.6));c.drawLine(200,y+80,1720,y+80,ln('FFFFFF',3,.18))
    if T<b:                                            # what people may report: marker drawn ahead
        rr(c,FLX-20,y-156,40,150,12,pt('FFFFFF'));k=sm((t-1.2)/.8);rr(c,FLX+120*k-20,y+6,40,150,12,pt(CY));label(c,'HOW IT MAY LOOK',860,130,t-.4,76);arrow(c,(FLX+20,y+200),(FLX+20+100*k,y+200),YE,k,10)
    else:
        k=1-sm((T-b)/.5);rr(c,FLX-20,y-156,40,150,12,pt('FFFFFF'));rr(c,FLX+120*k-20,y+6,40,150,12,pt(CY));c.drawLine(FLX,y-250,FLX,y+250,ln('E0453A',5,1-k));label(c,'WHERE THEY REALLY ARE: IN LINE',860,130,T-b,76,bg=YE)
@shot(v(50)-.2)
def tests(c,t,T):
    night(c,t);b=wd(50,'the moving object')-.2
    if T<b:
        panel(c,960,570,1500,560,back(t/.4),'2A3A80')
        for i,(n_,q) in enumerate((('DAVID EAGLEMAN',0),('TERRENCE SEJNOWSKI',1))):ex(c,('fl%d'%i,1),t,560+800*i,g=820,s=1.15,f=1-2*i,cols=MEN[i],hatless=True,pose=P(arm=((40,-20),(1.+i,.4,(76,-90))),bl=(1.2+i,3.4)));label(c,n_,560+800*i,920,t-.4-.4*i,56)
        x,u=flash(c,fr_(t),420);return
    for i,(m,s_) in enumerate((('go','GOES ON'),('stop','STOPS'),('turn','TURNS BACK'))):
        y=300+290*i;k=back((T-b-[0,wd(50,'stopped')-b,wd(50,'changed')-b][i])/.35)
        if k>0:c.save();c.translate(0,y);rr(c,190,-118,1540,250,24,pt('2A3A80'));c.restore();c.save();c.translate(0,y-300*0);c.scale(1,.72);flash(c,fr_(t),10,mode=m);c.restore();label(c,s_,360,y-70,T-b-[0,wd(50,'stopped')-b,wd(50,'changed')-b-.4][i],50,bg=YE)
@shot(v(51)-.2)
def after_(c,t,T):
    night(c,t);k=sm((T-wd(51,'after')+.2)/.8);y=600;c.drawLine(260,y,1660,y,ln('FFFFFF',12));c.drawLine(960,y-180,960,y+60,ln('FFFFFF',10));label(c,'FLASH',960,y-230,t-.3,70);k>0 and c.drawLine(960,y,960+640*k,y,ln(YE,26));label(c,'WHAT HAPPENS AFTER IT COUNTS TOO',900,150,T-wd(51,'after')+.1,72,bg=YE);label(c,'BEFORE',560,y+110,t-.7,58);label(c,'AFTER',1360,y+110,t-1.,58);u=(t*.5)%1;rr(c,lerp(280,1600,u)-16,y-60,32,120,10,pt(CY))
@shot(v(52)-.2)
def brain(c,t,T):
    dots(c,'2A3A80','30428C',t);b=v(53)-.1;c.save();c.translate(960,560);c.scale(1.25,1.25);br=1+.012*sin(t*2);c.scale(br,br);fill(c,smooth([(-250,60),(-270,-60),(-200,-180),(-60,-230),(100,-215),(220,-130),(260,0),(210,90),(120,110),(90,190),(20,190),(0,120),(-150,140)],100),'F29AB0',18,.18);[c.drawPath(poly(spline(p,20),False),ln('C9607E',11)) for p in(((-210,-40),(-140,-100),(-90,-40),(-150,20)),((-80,-190),(-20,-120),(40,-170),(80,-100)),((60,-30),(130,-70),(190,-10),(140,50)),((-60,70),(0,20),(50,60)))];c.restore()
    for i in range(5):
        u=(t*.32+i/5)%1;x=lerp(1860,1200,u);rr(c,x-30,480+60*sin(i*2.3)-24,60,48,10,pt((CY,YE)[i%2],sm(u*5)*(1-sm((u-.85)/.15))))
    label(c,'ONE IDEA: THE BRAIN USES WHAT COMES NEXT',870,130,t-.5 if T<b else -1,64);label(c,'OTHER EXPLANATIONS ARE STILL DEBATED',870,130,T-b-.1,66,bg=YE)
@shot(v(54)-.2)
def screen_(c,t,T):
    dots(c,'BFD9E8','AFCDE0',t);rr(c,470,210,980,600,30,pt(NV));rr(c,500,240,920,540,16,pt(NI));rect(c,880,810,160,90,NV);rr(c,760,890,400,34,14,pt(NV));c.save();c.translate(960-960*.52,510-560*.52);c.scale(.52,.52);flash(c,fr_(t),560);c.restore();label(c,'SCREEN TIMING CAN HIDE THE EFFECT',860,130,T-wd(54,'display')+.2,70,bg=YE)
# ================================================================ 6 rubber hand
card(ve(54)+.45,6)
RX1,RX2=1190,620                                       # the rubber hand; the real hand, behind the screen
def table(c):
    c.drawPaint(pt('C98A5B'));[rect(c,0,i*135,1920,6,'B5784A') for i in range(9)]
def tb(c,t,sync=None,see=0.,screen=1.,br=True):
    """table from above; see = how clear the hidden hand is drawn"""
    table(c);hand(c,RX1,560,1.35,0,'F2C3A0','4C6FB8',seam=True)
    if see>0:c.save();c.saveLayerAlpha(None,int(255*see));hand(c,RX2,560,1.35,0,'E0A17A','4C6FB8');c.restore();c.restore()
    if screen>0:
        c.save();c.saveLayerAlpha(None,int(255*(1-.72*see)));rr(c,RX2-270,150,540,800,20,pt('3A4A7A'));rr(c,RX2-250,170,500,760,14,pt('4C5E94'));c.restore();c.restore();rr(c,RX2+262,120,44,860,12,pt(NV,.25));rr(c,RX2+250,110,44,860,12,pt('2A3A6A'))
    if br:
        a=.5-.5*cos(t*3.2);q=.5-.5*cos(t*3.2+(0 if sync else 2.6));brush(c,RX1+4,lerp(400,620,a),24,.95);see>.3 and brush(c,RX2+4,lerp(400,620,q),24,.95)
        return a,q
@shot(v(55)-.2)
def hidden(c,t,T):tb(c,t,True,0.,1.,False);label(c,'A HAND ON THE TABLE',1250,1000,t-.5,60);label(c,'YOUR HAND IS BEHIND HERE',620,560,T-wd(55,'while your'),56,bg=YE);pulse(c,RX1,540,230,390,(t-.6) if T<wd(55,'while your') else -1)
@shot(v(56)-.2)
def brushed(c,t,T):
    k=.75*sm((T-wd(56,'the hidden'))/.6);b=wd(56,'the visible');tb(c,t,True,k,1.,T>wd(56,'were brushed')-.6);label(c,'BOTVINICK & COHEN',900,90,t-.4 if T<b else -1,64);label(c,'RUBBER HAND',1250,1000,T-b,60,bg=YE);label(c,'REAL HAND, HIDDEN',620,1000,T-wd(56,'the hidden'),60);pulse(c,RX1,540,230,390,T-b if T<wd(56,'the hidden') else -1);pulse(c,RX2,540,230,390,T-wd(56,'the hidden') if T<wd(56,'were brushed')-.4 else -1)
@shot(v(57)-.2)
def sync_(c,t,T):tb(c,t,True,.75);label(c,'SAME TIME',900,90,t-.3,76,bg=YE);label(c,'“I FEEL IT HERE”',1420,230,T-wd(57,'feeling'),60)
@shot(v(58)-.2)
def async_(c,t,T):tb(c,t,False,.75);label(c,'NOT AT THE SAME TIME',900,90,t-.3 if T<v(59)-.1 else -1,76);label(c,'TIMING MATTERED',900,90,T-v(59),76,bg=YE)
@shot(v(60)-.2)
def three(c,t,T):
    dots(c,'F7C9B8','F3B9A4',t)
    for i,(s_,w_) in enumerate((('VISION','Vision'),('TOUCH','touch'),('BODY POSITION','sense of'))):
        a=T-wd(60,w_)+.15;k=back(a/.4);x=400+560*i
        if k>0:
            panel(c,x,540,470,520,k);c.save();c.translate(x,500);c.scale(k,k)
            if i==0:c.drawPath(smooth([(-150,0),(0,-100),(150,0),(0,100)],50),pt('FFFFFF'));c.drawPath(smooth([(-150,0),(0,-100),(150,0),(0,100)],50),ln(NV,10));z=30*sin(t*1.5);c.drawCircle(z,0,56,pt('3B7A57'));c.drawCircle(z,0,28,pt(NV));c.drawCircle(z+12,-14,10,pt('FFFFFF'))
            if i==1:hand(c,0,30,.78,0,cuff='8B45C4',L=150);brush(c,40,-20+60*sin(t*3),30,.5)
            if i==2:c.save();c.translate(-10,150);c.scale(1,1);[ex(c,('bp',1),t,10,g=0,s=.85,cols=VIS[3],hatless=True,shade=False,pose=P(arm=((60,-60),(1.5,.6,(84,-150)),(3.,.6,(60,-60)))))];c.restore()
            c.restore();label(c,s_,x,880,a-.1,58,bg=(YE,CY,'9BE08A')[i])
@shot(v(61)-.2)
def notall_(c,t,T):
    dots(c,'BFDFB2','B2D3A5',t);[ex(c,('na%d'%i,1),t,330+420*i,g=960,s=1.25,f=1,cols=VIS[i],hatless=True,pose=P(smile=(.9,-.2,.7,.1)[i],bl=(1.+i*.4,),head=(.05,-.05,.0,.06)[i])) for i in range(4)];[label(c,s_,330+420*i,440,t-.5-.25*i,56,bg=(YE,'FFFFFF')[i%2]) for i,s_ in enumerate(('STRONG','NOTHING','STRONG','A LITTLE'))]
@shot(v(62)-.2)
def setup(c,t,T):tb(c,t,True,.0,1.,True);label(c,'ILLUSTRATION: NO NEED TO TRY IT',900,90,t-.5,68,bg=YE)
@shot(v(63)-.2)
def diagram(c,t,T):
    b=v(65)-.1;tb(c,t,True,.75*sm((T-wd(63,'one hand'))/.6),1.,T>b);label(c,'YOUR HAND: OUT OF SIGHT',620,1000,T-wd(63,'one hand')-.1,58);label(c,'ARTIFICIAL HAND: IN VIEW',1330,1000,T-v(64),58,bg=YE)
    pulse(c,RX2,540,230,390,T-wd(63,'one hand') if T<v(64)-.1 else -1);pulse(c,RX1,540,230,390,T-v(64) if T<b else -1)
    if T>b:label(c,'TWO BRUSHES, ONE RHYTHM',860,80,T-b-.1,64)
# ================================================================ 5 hearing a face
card(ve(65)+.45,5)
BA1=[ve(66)+.55,ve(66)+1.6,ve(66)+2.65];BA2=[ve(67)+.55,ve(67)+1.6,ve(67)+2.65];BA3=[wd(73,'the audio')+.0]
def booth(c,t):dots(c,'9FD3CB','90C6BE',t)
@shot(v(66)-.2)
def listen(c,t,T):
    booth(c,t);rr(c,570,170,800,760,30,pt(NV,.2));rr(c,556,156,800,760,30,pt('6E3A7E'));[rr(c,576+i*96,176,60,720,24,pt('7F4A90')) for i in range(8)];label(c,'PICTURE HIDDEN',956,850,t-.5,60);on=any(a<=T<a+.5 for a in BA1);speaker(c,956,480,.85,t,1. if on else 0.,YE);[echo(c,956,560,(T-a)/.9,420,'FFFFFF',10,2) for a in BA1 if 0<T-a<.9];label(c,'JUST LISTEN',860,90,T-ve(66)+.2,64,bg=YE)
from b1 import speaker
def talk(c,t,T,L,x=960,y=620,s=1.25):o,g=ga(T,L);face_(c,x,y,s,o,g,t)
@shot(v(67)-.2)
def watch(c,t,T):booth(c,t);talk(c,t,T,BA2);label(c,'WATCH THE MOUTH',960,90,t-.5,68,bg=YE)
@shot(v(68)-.2)
def whichs(c,t,T):booth(c,t);face_(c,960,600,1.2,.24,0,t);ask(c,'WHAT DID YOU HEAR?',860,110,T,v(68),ve(68)+4.9,84)
@shot(v(69)-.2)
def mcg(c,t,T):
    booth(c,t);b=wd(69,'can change')-.1;face_(c,560,600,1.,.24+.3*max(0,sin(t*4)),0,t);speaker(c,1400,540,.95,t,1.,YE);label(c,'THE MCGURK EFFECT',860,100,t-.3,80,bg=YE);label(c,'WHAT YOU SEE',560,1000,T-wd(69,'visual'),58);label(c,'WHAT YOU HEAR',1400,1000,T-wd(69,'auditory'),58);k=sm((T-b)/.6)
    if k>0:arrow(c,(840,560),(840+280*k,560),'E0453A',1.,18)
@shot(v(70)-.2)
def two_(c,t,T):
    dots(c,'2A3A80','30428C',t);panel(c,960,560,1500,640,back(t/.4),'EAF3F6')
    for i,n_ in enumerate(('HARRY MCGURK','JOHN MACDONALD')):ex(c,('mm%d'%i,1),t,560+800*i,g=850,s=1.35,f=1-2*i,cols=MEN[(1,2)[i]],hatless=True,pose=P(arm=((40,-20),(1.+i*1.4,.4,(80,-80)),(3.+i*1.4,.4,(40,-20))),bl=(1.2+i,3.4)));label(c,n_,560+800*i,960,t-.4-.4*i,58,bg=YE)
    lips(c,960,520,.6,.24+.5*max(0,sin(t*3)));c.drawCircle(960,520,0,pt(NV))
@shot(v(71)-.2)
def part_(c,t,T):
    dots(c,'2A3A80','30428C',t);face_(c,960,620,1.05,.24+.4*max(0,sin(t*4)),.3,t)
    for q,s_,w_,h in((-1,'SOUND','sound',YE),(1,'MOUTH','when you see',CY)):
        a=T-wd(71,w_)
        if a>0:c.drawPath(poly(spline([(960+q*620,520),(960+q*460,440),(960+q*330,520)],20),False),ln(h,12,sm(a/.3)));label(c,s_,960+q*690,560,a,66,bg=h)
@shot(v(72)-.2)
def drawn(c,t,T):booth(c,t);face_(c,560,600,1.,.24,0,t);speaker(c,1400,540,.95,t,0.,YE);label(c,'DRAWN MOUTH',560,1000,T-v(72)-.1,58);label(c,'COMPUTER VOICE',1400,1000,T-wd(72,'computer')+.1,58);label(c,'ILLUSTRATION, NOT A TESTED EXPERIMENT',800,100,T-wd(72,'only'),64,bg=YE)
@shot(v(73)-.2)
def gaba(c,t,T):booth(c,t);o,g=ga(T,[wd(73,'makes')+.1,BA3[0]]);face_(c,560,600,1.,o,g,t);speaker(c,1400,540,.95,t,0.,YE);label(c,'MOUTH: GA',560,1000,T-wd(73,'makes'),72,bg=YE);label(c,'SOUND: BA',1400,1000,T-wd(73,'the audio')+.5,72,bg=YE)
@shot(v(74)-.2)
def dah(c,t,T):booth(c,t);head(c,960,640,1.5,t,False);label(c,'“DA”?',960,170,T-wd(74,'something'),130,bg=YE);label(c,'NOT FOR EVERYONE',960,980,T-ve(74)+2.2,66)
from b1 import head
@shot(v(75)-.2)
def vary(c,t,T):
    dots(c,'F7C9B8','F3B9A4',t)
    label(c,'YOU MAY NOT NOTICE IT HERE',860,130,t-.4,76,bg=YE)
    for i,(s_,w_) in enumerate((('SPEAKER','speaker'),('SOUND','sound'),('SCREEN','viewing'))):
        a=T-wd(75,w_)+(.55 if i==2 else .15);k=back(a/.4);x=400+560*i
        if k>0:
            panel(c,x,540,470,520,k);c.save();c.translate(x,520);c.scale(k,k)
            if i==0:c.save();c.clipRect(skia.Rect.MakeXYWH(-225,-230,450,420));face_(c,0,40,.55,.24+.3*max(0,sin(t*4)),0,t);c.restore()
            if i==1:speaker(c,0,-6,.72,t,1.,YE)
            if i==2:rr(c,-180,-120,360,230,18,pt(NV));rr(c,-164,-104,328,198,8,pt('A9D8EE'));lips(c,0,-6,.55,.5);rect(c,-30,110,60,40,NV);rr(c,-90,146,180,18,8,pt(NV))
            c.restore();label(c,s_,x,880,a-.1,58,bg=(YE,CY,'9BE08A')[i])
