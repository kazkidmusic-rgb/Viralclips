from w import *
from b1 import speaker,head
from b2 import panel
# ================================================================ 4 colour words
card(ve(75)+.45,4)
RT=6.9
def white(c):c.drawPaint(pt('FFFFFF'))
@shot(v(76)-.2)
def row1(c,t,T):white(c);shapes(c,T-ve(76)) if T>ve(76) else 0;label(c,'NAME THE COLORS',860,130,t-.3,84,bg=YE) if T<ve(76) else ask(c,'NAME THE COLORS',860,130,T,ve(76),ve(76)+RT,84)
@shot(v(77)-.2)
def row2(c,t,T):white(c);words(c,T-ve(77)) if T>ve(77) else 0;label(c,'NAME THE INK, NOT THE WORD',860,130,t-.3,78,bg=YE) if T<ve(77) else ask(c,'NAME THE INK',860,130,T,ve(77),ve(77)+RT,84)
@shot(v(78)-.2)
def clash(c,t,T):
    dots(c,'F2E2B8','EAD6A2',t);head(c,960,640,1.4,t,False);k=6*sin(t*9);label(c,'“BLUE!”',420,430+k,t-.5,100);c.save();label(c,'“RED!”',1500,430-k,t-.8,100,bg=YE);c.restore();text(c,'BLUE',960,230,150,INK[0][1])
@shot(v(79)-.2)
def stroop(c,t,T):
    dots(c,'CDE8C2','BFDFB2',t);ex(c,('st',1),t,360,g=1000,s=1.6,cols=MEN[0],hatless=True,pose=P(arm=((40,-20),(1.,.5,(84,-110))),bl=(1.3,4.),gaze=(1,0)));label(c,'JOHN RIDLEY STROOP',860,110,t-.3,72,bg=YE);[(panel(c,820+360*i,560,320,430,back((t-.8-.3*i)/.4)),t>1.1+.3*i and [text(c,s_,820+360*i,470+j*110,84,h) for j,(s_,h) in enumerate(R)]) for i,R in enumerate(((('RED','E0363C'),('BLUE','2F6FE0'),('GREEN','2E9E4F')),(('RED','2F6FE0'),('BLUE','2E9E4F'),('GREEN','E0363C')),))]
    t>1.8 and (panel(c,1540,560,320,430,back((t-1.4)/.4)),[rr(c,1540-90,410+j*110,180,70,14,pt(h)) for j,h in enumerate(('E0363C','2F6FE0','2E9E4F'))])
@shot(v(80)-.2)
def slow(c,t,T):
    dots(c,'CDE8C2','BFDFB2',t);b=v(81)-.1
    if T<b:
        for i,(s_,q,h) in enumerate((('COLOR PATCHES',.45,'9BE08A'),('CONFLICTING WORDS',.8,'FF8FA3'))):y=420+260*i;k=sm((t-.6-.4*i)/1.4);rr(c,420,y,1160,110,30,pt('FFFFFF'));rr(c,420,y,max(60,1160*q*k),110,30,pt(h));label(c,s_,420+300,y-54,t-.4-.4*i,54)
        label(c,'NAMING COLORS TOOK LONGER',860,130,T-v(80)-.3,76,bg=YE);label(c,'ONLY A SKETCH, NOT DATA',960,960,t-1.,50)
    else:
        for i,(h,s_) in enumerate((('E0363C','BLUE'),('2E9E4F','RED'),('2F6FE0','GREEN'))):k=back((T-b-.2*i)/.35);k>0 and (panel(c,460+500*i,540,440,260,k),text(c,s_,460+500*i,592,150,h))
        label(c,'READING THEM WAS A DIFFERENT STORY',860,130,T-b-.2,72,bg=YE)
def mini(c,x,y,s,f):c.save();c.translate(x,y);c.scale(s,s);c.translate(-960,-550);f(c);c.restore()
@shot(v(82)-.2)
def short(c,t,T):
    dots(c,'BFD9E8','AFCDE0',t);a=v(85)-.1
    for i,f in enumerate((shapes,words)):k=back((t-.2-.3*i)/.4);k>0 and (panel(c,500+920*i,560,860,480,k),mini(c,500+920*i,560,.48*k,f))
    if T<a:label(c,('TAKE YOUR TIME' if T>wd(83,'take') else 'KEEP THE LETTERS CLEAR') if T<v(84)-.1 else 'NAME THE INK IN BOTH',880,130,(T-(wd(83,'take') if T>wd(83,'take') else v(82))) if T<v(84)-.1 else T-v(84)+.1,72,bg=YE)
    else:
        for i,(s_,w_) in enumerate((('SAME COLORS','matched colors'),('SAME NUMBER','counts'),('SAME ORDER','order'))):label(c,s_,450+510*i,160 if i<2 else 960,T-wd(85,w_)+.1,60,bg=YE) if i<2 else label(c,s_,640,960,T-wd(85,w_)+.1,60,bg=YE)
        label(c,'SAME TIME',1280,960,T-wd(86,'same time')+.6,60,bg=YE)
@shot(v(87)-.2)
def famil(c,t,T):
    dots(c,'F2E2B8','EAD6A2',t);x=lerp(1500,980,sm((t-1.)/1.6))+8*sin(t*8);ex(c,('fa',1),t,430,g=1000,s=1.7,pose=P(arm=((40,-20),(1.,.5,(94,-80))),bl=(1.,3.2,5.),gaze=(1,0)));rr(c,1500,360,300,300,40,pt(INK[1][1]));panel(c,x+100,510,440,260);text(c,'RED',x+100,570,170,INK[1][1]);label(c,'THE WORD GETS IN THE WAY',860,130,T-wd(87,'get in'),74,bg=YE);label(c,'COLOR',1650,740,t-.5,60)
@shot(v(88)-.2)
def skip_(c,t,T):
    dots(c,'BFD9E8','AFCDE0',t);[rr(c,420+240*i,380,200,130,24,pt(q[1])) for i,q in enumerate(INK)];ex(c,('sk',1),t,960,g=1030,s=1.25,pose=P(smile=.9,arm=((40,-20),(1.,.4,(80,-120))),bl=(1.2,3.8)));label(c,'HARD TO SEE THE COLORS?',860,130,t-.3 if T<wd(88,'skip')-.1 else -1,72);label(c,'SKIP THE TEST, KEEP LISTENING',860,130,T-wd(88,'skip'),72,bg=YE)
# ================================================================ 3 leading questions
card(ve(88)+.45,3)
def car(c,x,y,s,h,f=1,t=0.,dent=0.):
    c.save();c.translate(x,y);c.scale(s*f,s);c.drawPath(ell(0,6,250,18),pt(NV,.2));fill(c,smooth([(-240,-20),(-236,-86),(-150,-104),(-90,-176),(70,-176),(140,-104),(226-34*dent,-88),(240-46*dent,-20)],50),h,10,.2);c.drawPath(poly([(-126,-106),(-78,-160),(-14,-160),(-14,-106)]),pt('CDE8F0'));c.drawPath(poly([(4,-106),(4,-160),(62,-160),(112,-106)]),pt('CDE8F0'));c.drawCircle(222-40*dent,-66,12,pt(YE))
    for q in(-140,140):c.drawCircle(q,-14,44,pt(NV));c.drawCircle(q,-14,20,pt('C9D2DA'));a=x/44*f;[c.drawLine(q,-14,q+18*cos(a+i*2.09),-14+18*sin(a+i*2.09),ln(NV,4)) for i in range(3)]
    c.restore()
def crash(c,t,loop=None):
    """two cars touch and stop; nobody is hurt, no glass breaks"""
    if loop:t=t%loop
    rect(c,0,0,1920,1080,'A9D8EE');rect(c,0,640,1920,440,'9BC48A');rect(c,0,740,1920,340,'8A8FA0');[rect(c,60+i*260,900,150,14,'F4EEDC') for i in range(8)];u=min(1,t/1.8);k=u*(1.4-.4*u);d=sm((t-1.75)/.15);b=26*d*np.exp(-max(0,t-1.8)*3);car(c,lerp(-300,745,k)-b,860,1.,'E0453A',1,t,d);car(c,lerp(2220,1175,k)+b,860,1.,'3F63C9',-1,t,d)
    if 0<t-1.8<.7:[c.drawPath(tube([(960+cos(a)*(50+90*(t-1.8)),790+sin(a)*(50+90*(t-1.8))),(960+cos(a)*(100+200*(t-1.8)),790+sin(a)*(100+200*(t-1.8)))],[7,2]),pt('FFFFFF',1-(t-1.8)/.7)) for a in np.arange(7)*.9]
def cinema(c,t,film=True):
    c.drawPaint(pt('2A2348'));rr(c,340,120,1240,700,16,pt('FFFFFF'));c.save();c.clipRect(skia.Rect.MakeXYWH(360,140,1200,660));c.translate(360,122);c.scale(.625,.625);c.translate(0,20);crash(c,t,5.);c.restore()
    for i in range(7):x=170+i*265;c.drawCircle(x,930+(i%2)*14,58,pt('171230'));rr(c,x-100,980+(i%2)*14,200,160,50,pt('171230'))
@shot(v(89)-.2)
def film(c,t,T):cinema(c,t);label(c,'WATCH, THEN DESCRIBE IT',860,70,T-wd(89,'you might'),62)
@shot(v(90)-.2)
def wording(c,t,T):
    dots(c,'F7C9B8','F3B9A4',t);panel(c,960,540,1240,360,back(t/.35));text(c,'HOW FAST WERE THEY GOING',960,500,88,NV);text(c,'WHEN THEY',820,630,88,NV);t>.5 and rr(c,1040,555,330,96,20,pt(YE));t>.5 and text(c,'?',1205,634,92,'E0453A')
@shot(v(91)-.2)
def loft(c,t,T):
    b=wd(91,'and asked')-.1
    if T<b:cinema(c,t);label(c,'LOFTUS & PALMER',860,70,t-.3,64,bg=YE)
    else:
        q=T-b;dots(c,'BFD9E8','AFCDE0',t);ex(c,('l1',1),t,420,g=1000,s=1.6,cols=VIS[1],hatless=True,pose=P(arm=((60,-60),(3.5,.4,(84,-90)),(6.,.4,(60,-60))),bl=(1.,4.,6.)));ex(c,('l2',1),t,1500,g=1000,s=1.6,f=-1,cols=VIS[3],hatless=True,pose=P(bl=(2.,5.),head=.05));label(c,'HOW FAST WERE THE CARS GOING?',900,170,q-.2,70)
VB=(('SMASHED INTO',.86,'E0453A'),('HIT',.62,'F08A1C'),('CONTACTED',.44,'2E9E4F'))
@shot(v(92)-.2)
def verbs(c,t,T):
    dots(c,'F2E2B8','EAD6A2',t)
    for i,(s_,q,h) in enumerate(VB):
        x=400+560*i;k=back((t-.2-.3*i)/.4)
        if k>0:
            panel(c,x,540,500,540,k);c.save();c.translate(x,600);c.scale(k,k);c.drawPath(skia.Path().addArc(skia.Rect.MakeLTRB(-180,-180,180,180),180,180),ln('C9D2DA',30));u=q*sm((t-.6-.3*i)/1.3);c.drawPath(skia.Path().addArc(skia.Rect.MakeLTRB(-180,-180,180,180),180,180*u),ln(h,30));a=pi+pi*u+.02*sin(t*7);c.drawLine(0,0,130*cos(a),130*sin(a),ln(NV,14));c.drawCircle(0,0,22,pt(NV));text(c,s_,0,120,68,NV);c.restore()
    label(c,'THE VERB CHANGED THE SPEED ESTIMATE',860,130,T-v(92)-.4,70,bg=YE);label(c,'SKETCH, NOT EXACT NUMBERS',960,960,t-1.2,50)
def shards(c,x,y,k,n=16):
    g=np.random.default_rng(5)
    for i in range(n):a=g.uniform(0,6.28);r=g.uniform(30,250)*k;s=g.uniform(12,34);px,py=x+cos(a)*r,y+sin(a)*r*.35;c.drawPath(poly([(px-s,py),(px+s*.4,py-s*.7),(px+s*.8,py+s*.4)]),pt('CDEFFF',.95));c.drawPath(poly([(px-s,py),(px+s*.4,py-s*.7),(px+s*.8,py+s*.4)]),ln('8FB9D0',3))
@shot(v(93)-.2)
def glass(c,t,T):
    b=v(94)-.1;d=wd(94,'yet')-.2
    if T<b:dots(c,'BFD9E8','AFCDE0',t);panel(c,960,520,1240,360,back(t/.35));text(c,'DID YOU SEE',960,480,100,NV);text(c,'ANY BROKEN GLASS?',960,620,118,'E0453A')
    else:
        crash(c,3.);label(c,'THE FILM HAD NONE',860,130,T-b if T<d else -1,72,bg=YE)
        if T>d:q=T-d;c.save();c.drawPath(smooth([(560,520),(600,280),(960,210),(1330,280),(1380,520),(960,610)],80),pt('FFFFFF',.94*sm(q/.4)));shards(c,960+14*sin(t*1.6),440+10*sin(t*2.3),sm((q-.2)/.6),18);c.restore();label(c,'SOME REMEMBERED IT ANYWAY',860,130,q-.2,72)
@shot(v(95)-.2)
def limits(c,t,T):
    dots(c,'CDE8C2','BFDFB2',t);b=v(96)-.1;ex(c,('li',1),t,400,g=1000,s=1.6,pose=P(arm=((40,-20),(1.,.4,(84,-120))),bl=(1.,4.,6.5)));panel(c,1200,540,900,560,back(t/.4))
    if T<b:[check(c,860,400+i*130,34,(t-.6-.4*i)/.3) or label(c,s_,1240,400+i*130,t-.6-.4*i,56) for i,s_ in enumerate(('CHOSEN FILMS','CHOSEN QUESTIONS','CHOSEN GROUPS'))]
    else:text(c,'NOT EVERY MEMORY',1200,500,92,NV);text(c,'IS UNRELIABLE',1200,630,92,'E0453A')
@shot(v(97)-.2)
def neutral(c,t,T):
    dots(c,'CDE8C2','BFDFB2',t);b=wd(97,'when you')-.1
    ex(c,('n1',1),t,360,g=1000,s=1.6,pose=P(arm=((40,-20),(.8,.4,(84,-90)),(4.5,.4,(40,-20))),bl=(1.,4.,6.5)));ex(c,('n2',1),t,1560,g=1000,s=1.6,f=-1,cols=VIS[0],hatless=True,pose=P(arm=((40,-20),(4.4,.4,(80,-100)),(6.,.4,(60,-60))),bl=(2.,5.),smile=.8));label(c,'“WHAT HAPPENED?”',570,270,T-wd(97,'neutral')+.1,88,bg=YE);label(c,'“WELL, FIRST I SAW…”',1390,290,T-b-.6,64)
# ================================================================ 2 change blindness
card(ve(97)+.45,2)
def shadowman(c,x,t,i,f):
    c.save();c.translate(x,930);c.scale(1.5*f,1.5);h='3F4A7E';b=3*sin(t*2+i);fill(c,smooth([(-62,0),(-70,-190),(-40,-300-b),(40,-300-b),(70,-190),(62,0)],50),h,8,.2);fill(c,ell(4,-366-b,52,60),h,8,.2);a=30*max(0,sin(t*2.4+i*2));fill(c,tube([(30,-260),(86,-220-a*.3),(120,-250-a)],[18,15,12],12),lt(h,.1),4,.2);c.restore()
@shot(v(98)-.2)
def twosp(c,t,T):
    street(c,t);shadowman(c,760,t,0,1);shadowman(c,1160,t,1,-1)
    if T>v(99)-.2:k=sm((T-v(99)-.2)/3.2);x=lerp(-800,2000,k);rr(c,x,420,720,520,14,pt('B9805A'));rr(c,x+26,446,668,468,8,pt('F3E3C3'));label(c,'THE VIEW IS BLOCKED',860,130,T-wd(99,'briefly'),68,bg=YE)
C0=ve(100)+.1
@shot(v(100)-.2)
def first(c,t,T):change(c,max(0,T-C0));label(c,'WATCH CLOSELY',860,130,t-.1 if T<C0 else -1,84,bg=YE);T<C0 and ring(c,1290,130,38,(C0-T)/(C0-v(100)+.2))
@shot(C0+CHD)
def chg(c,t,T):dots(c,'2A3A80','30428C',t);question(c,960,560,560,t/.4);ask(c,'DID ANYTHING CHANGE?',860,120,T,C0+CHD+.2,ve(101)+4.6,88)
def question(c,x,y,s,k,h=YE):
    if k>0:c.save();c.translate(x,y);c.scale(back(k),back(k));text(c,'?',0,s*.36,s,h);c.restore()
@shot(v(102)-.2)
def simons(c,t,T):
    dots(c,'F2E2B8','EAD6A2',t);[(ex(c,('si%d'%i,1),t,560+800*i,g=900,s=1.4,f=1-2*i,cols=MEN[(0,2)[i]],hatless=True,pose=P(arm=((40,-20),(1.+i,.4,(76,-90))),bl=(1.2+i,3.4,5.))),label(c,n_,560+800*i,985,t-.4-.4*i,60,bg=YE)) for i,n_ in enumerate(('DANIEL SIMONS','DANIEL LEVIN'))];label(c,'TESTED WITH REAL PEOPLE ON THE STREET',860,130,T-wd(102,'in a real')+.9,66)
R0=v(103)+.1
@shot(v(103)-.2)
def replay(c,t,T):change(c,max(0,T-R0),mark=True);label(c,'REPLAY',860,110,t-.1 if T<R0+4.2 else -1,72);label(c,'A DIFFERENT PERSON',860,130,T-R0-5.4,76,bg=YE)
def spot(c,x,w):
    c.save();c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x-330,220,660,640),26,26),skia.ClipOp.kIntersect,True);c.translate(x-1130,0);street(c,1.);return
@shot(R0+CHD+.05)
def walkby(c,t,T):
    street(c,t);b=v(105)-.1;[ex(c,('wb%d'%i,1),t,960+q*230,g=930,s=1.2,f=-q,cols=w,hatless=True,pose=P(bl=(1.,3.),arm=((40,-20),(.5+i,.4,(74,-76)),(2.+i,.4,(40,-20))))) for i,(q,w) in enumerate(((-1,A_),(1,B2)))];label(c,'SOME DIDN’T REPORT IT',860,130,t-.2 if T<b else -1,72);label(c,'IT DEPENDED ON THE SITUATION',860,130,T-b,72,bg=YE)
@shot(v(106)-.2)
def compare(c,t,T):
    dots(c,'2A3A80','30428C',t)
    for i,(s_,w) in enumerate((('FIRST',B1),('AFTER THE BOARD',B2))):
        k=back((t-.2-.3*i)/.4)
        if k>0:c.save();c.translate(500+920*i,520);c.scale(k,k);c.save();c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-380,-330,760,700),26,26),skia.ClipOp.kIntersect,True);c.translate(-1130,-570);street(c,1.);c.restore();c.save();c.translate(0,370);ex(c,('cp',i),t,0,g=-10,s=1.6,f=-1,cols=w,hatless=True,pose=P(bl=(1.+i,4.)));c.restore();c.restore();label(c,s_,500+920*i,955,t-.4-.3*i,64,bg=YE)
@shot(v(107)-.2)
def know(c,t,T):
    dots(c,'F7C9B8','F3B9A4',t);ex(c,('kn',1),t,480,g=1000,s=1.7,pose=P(arm=((60,-80),(1.,.4,(84,-140))),bl=(1.,3.4),gaze=(1,-1)));c.save();c.translate(1290,520);c.drawCircle(0,0,230,pt('CDE8F0'));c.restore();c.save();c.clipPath(ell(1290,520,226,226),skia.ClipOp.kIntersect,True);ex(c,('k2',1),t,1290,g=800,s=1.25,f=-1,cols=B2,hatless=True,pose=P(bl=(1.6,4.)));c.restore();c.drawCircle(1290,520,230,ln(NV,26));c.drawLine(1460,690,1600,840,ln(NV,44));label(c,'YOU KNOW WHERE TO LOOK',900,130,t-.4,76,bg=YE)
# ================================================================ 1 the unexpected event
card(ve(107)+.45,1)
@shot(v(108)-.2)
def intro1(c,t,T):
    room(c,'BFD9E8','D9A066',820,'AFCDE0');[c.drawCircle(300+i*330,980,0,pt(NV)) for i in range(3)]
    for i in range(4):h=('FFCD40','3F63C9')[i%2];ex(c,('in%d'%i,1),t,330+420*i,g=960,s=1.35,f=(1,1,-1,-1)[i],cols=dict(VIS[i],jac=h,jac2=dk(h,.2)),hatless=True,pose=P(arm=((84,-60),(1.+i*.6,.3,(96,-110)),(1.6+i*.6,.3,(84,-60))),bl=(1.+.3*i,3.6)))
    u=(t*.55)%2;q=u if u<1 else 2-u;x=lerp(480,1440,q);y=640-250*sin(pi*q);c.drawCircle(x,y,40,pt('FFFFFF'));c.drawCircle(x,y,40,ln(NV,6));label(c,'COUNT THE PASSES',860,130,T-wd(108,'counting'),84,bg=YE)
N0=ve(110)+.1
@shot(v(109)-.2)
def count(c,t,T):
    if T<N0:
        court(c,0.,False);rr(c,420,430,1080,260,40,pt('FFFFFF'));c.drawCircle(530,560,62,pt(TEAM['y'][0]));c.drawCircle(530,560,62,ln(NV,8));text(c,'COUNT YELLOW’S PASSES',1045,592,86,NV);label(c,'WHITE BALL ONLY',960,800,T-v(110)+.1,64,bg=YE);ring(c,960,330,46,(N0-T)/(N0-v(109)+.2));return
    court(c,min(CT-.01,T-N0))
@shot(N0+CT)
def howmany(c,t,T):dots(c,'2A3A80','30428C',t);text(c,'?',960,760,560,YE);ask(c,'HOW MANY PASSES?',860,130,T,N0+CT,v(111)-.3,88)
ANS=wd(111,'nine')-.1          # the number of passes appears, together with the voice
@shot(v(111)-.2)
def nine(c,t,T):
    dots(c,'2A3A80','30428C',t);k=back((T-ANS)/.4);k<=0 and text(c,'?',960,760,560,YE)
    if k>0:c.save();c.translate(960,560);c.scale(k,k);text(c,'9',0,190,560,YE);c.restore();[(c.drawCircle(960+430*cos(q),540+330*sin(q),40,pt('FFFFFF')),c.drawCircle(960+430*cos(q),540+330*sin(q),40,ln(CY,8))) for i in range(9) for q in [2*pi*i/9-pi/2] if T-ANS>.12*i]
    label(c,'YELLOW MADE %d PASSES'%N_PASS,860,110,T-ANS,84,bg=YE)
@shot(v(112)-.2)
def chab(c,t,T):
    dots(c,'F2E2B8','EAD6A2',t);b=wd(112,'studied')
    [(ex(c,('ch%d'%i,1),t,560+800*i,g=900,s=1.4,f=1-2*i,cols=MEN[(0,1)[i]],hatless=True,pose=P(arm=((40,-20),(1.+i,.4,(76,-90))),bl=(1.2+i,3.4,5.))),label(c,n_,560+800*i,985,t-.3-.3*i,60,bg=YE)) for i,n_ in enumerate(('DANIEL SIMONS','CHRISTOPHER CHABRIS'))];label(c,'NOTICING THE UNEXPECTED',860,130,T-wd(112,'noticed')+.3,76)
@shot(v(113)-.2)
def depend(c,t,T):
    dots(c,'CDE8C2','BFDFB2',t);a=wd(113,'the difficulty');b=wd(113,'the similarity')
    for i,(s_,q) in enumerate((('HOW HARD THE TASK IS',a),('HOW SIMILAR IT LOOKS',b))):
        k=back((T-q)/.4);x=500+920*i
        if k>0:
            panel(c,x,540,800,520,k);c.save();c.translate(x,520);c.scale(k,k)
            if i==0:[(c.drawCircle(-220+220*j,-30+60*sin(t*3+j*2),44,pt(('FFFFFF','E8682A','FFFFFF')[j])),c.drawCircle(-220+220*j,-30+60*sin(t*3+j*2),44,ln(NV,7))) for j in range(3)];text(c,'1, 2, 3…',0,190,96,NV)
            else:[c.drawCircle(-270+135*j,-60+10*sin(t*2+j),42,pt(YE)) for j in range(4)];c.drawCircle(270,-60,42,pt('E9B93A'));[c.drawCircle(-270+135*j,110+10*sin(t*2+j),42,pt(YE)) for j in range(4)];rr(c,228,68,84,84,10,pt('8B45C4'))
            c.restore();label(c,s_,x,890,T-q-.2,60,bg=YE)
    label(c,'WHAT PEOPLE NOTICED DEPENDED ON…',860,130,t-.6,68)
R1=ve(114)+.2
@shot(v(114)-.2)
def again1(c,t,T):
    q=T-R1;court(c,min(max(0,q),CT-.01),hl=sm((T-v(115)-3.8)/.4) if T<v(116)+4 else 1.);label(c,'THIS TIME, DON’T COUNT',860,130,t-.1 if T<R1+.3 else -1,80,bg=YE);T<R1 and ring(c,960,560,70,(R1-T)/(R1-v(114)+.2));label(c,'SAME SCENE',420,110,T-v(116) if T<v(117)+0 else -1,68);label(c,'NEW GOAL',420,110,T-v(117),72,bg=YE)
# ================================================================ ending
@shot(R1+CT)
def most(c,t,T):
    from b1 import icon,HT
    dots(c,'1E9E8C','2BB09D',t);hi=int(t/.45)%10
    for i in range(10):
        n=10-i;x=260+350*(i%5);y=384+424*(i//5);q=back((t-.05*i)/.35)
        if q>0:c.save();c.translate(x,y);c.scale(q,q);rr(c,-150,-190,300,380,30,pt('FFFFFF'));rr(c,-136,-176,272,270,22,pt(HT[i]));c.save();c.clipRect(skia.Rect.MakeXYWH(-136,-176,272,270));icon(c,n,t+i*.3);c.restore();text(c,str(n),0,172,78,NV);c.restore()
    label(c,'WHICH ONE SURPRISED YOU MOST?',800,96,T-v(118)+.5,64,bg=YE)
@shot(v(119)-.2)
def tell(c,t,T):
    dots(c,'F7C9B8','F3B9A4',t);ex(c,('te',1),t,430,g=1000,s=1.8,pose=P(arm=((40,-20),(.5,.4,(94,-130))),smile=1.,bl=(1.,)));panel(c,1240,520,900,300,back((t-.3)/.4));t>.6 and text(c,'TRY AGAIN: NO. _',1240,550,76,NV);label(c,'TELL US IN THE COMMENTS',1240,810,t-.6,64,bg=YE)
@shot(v(120)-.2)
def task(c,t,T):
    street(c,t);z=P(bl=(1.,4.),arm=((40,-20),(2.5,.4,(60,-140))),gaze=((1,0),(3.,.3,(1,-1))));ex(c,('ta',1),t,500,g=960,s=1.5,pose=z);[ex(c,('tb%d'%i,1),t,1100+260*i,g=930,s=1.1,f=(1,-1,1)[i],cols=VIS[i],hatless=True,pose=P(bl=(1.+i,))) for i in range(3)];label(c,'FIRST: WHAT WAS I LOOKING FOR?',860,130,t-.2,76,bg=YE)
import ending
@shot(ending.start(wd(121,'Join')))
def outro(c,t,T):ending.draw(c,t)
