"""worlds and props for the ten mind tricks, version 8. Everything that is measured is drawn by ONE function with fixed numbers."""
from t93 import *
GR='3DBE74';RD='E0453A';PG='C6C6C6'
def G(c,x,y,s=1.,r=0.):c.save();c.translate(float(x),float(y));c.rotate(float(r));c.scale(float(s),float(s))
YOU=dict(jac='FFC93B',jac2='F2A92B',tro='2B3A73',hair='5B2A86',skin='E9A57C',nopack=1)
def me(c,key,t,x,g=1000,s=1.7,f=1,**p):
    p.setdefault('bl',(1.2,3.7,6.4,9.1,12.));ex(c,(key,1),t,x,g=g,s=s,f=f,D=26,pose=P(**p))
# ------------------------------------------------ the brain: the opponent. mood: smug, happy, sly, lose, think, calm
def brain(c,x,y,s,t,mood='calm',look=(0,0),up=0.,k=1.):
    if k<=0:return
    b=1+.02*sin(t*2.6);G(c,x,y+(-14*abs(sin(t*6)) if mood=='happy' else 5*sin(t*2)),s*k,(4*sin(t*5) if mood=='happy' else 2*sin(t*1.7)));h='F49AB0';d='D66E8C'
    c.drawPath(ell(0,214,120,14),pt(NV,.22));[c.drawPath(tube([(q*42,110),(q*46,160),(q*(50+(6*sin(t*6+q) if mood=='happy' else 0)),200)],[13,12,11],12),pt(d)) for q in(-1,1)];[c.drawPath(ell(q*58,206,26,13),pt(NV)) for q in(-1,1)]
    for q in(-1,1):
        A={'happy':[(q*150,20),(q*204,-50),(q*196,-130+18*sin(t*9+q))],'smug':[(q*148,30),(q*206,66),(q*150,96)],'think':[(q*148,30),(q*(198 if q<0 else 190),96),(q*(150 if q<0 else 92),(110 if q<0 else 92))],'lose':[(q*146,40),(q*180,110),(q*176,170)]}.get(mood,[(q*148,30),(q*200,80),(q*206,130+6*sin(t*2+q))])
        if up and q>0:A=[(148,20),(212,-20),(236,-110)]
        c.drawPath(tube(spline(A,14),[14]*14),pt(d));c.drawCircle(float(A[-1][0]),float(A[-1][1]),20,pt(h))
    c.save();c.scale(b,2-b);O=smooth([(-150,60),(-172,-10),(-150,-80),(-96,-126),(-40,-140),(0,-128),(40,-140),(96,-126),(150,-80),(172,-10),(150,60),(96,112),(30,122),(0,112),(-30,122),(-96,112)],110);fill(c,O,h,16,.2)
    c.save();c.clipPath(O,skia.ClipOp.kIntersect,True)
    for q in(-1,1):
        for L in([(q*4,-128),(q*2,-90),(q*8,-60)],[(q*40,-130),(q*70,-104),(q*50,-76),(q*84,-62)],[(q*108,-118),(q*112,-86),(q*140,-70)],[(q*168,-30),(q*132,-20),(q*138,14),(q*112,34)],[(q*160,50),(q*126,62),(q*110,92)],[(q*70,118),(q*66,96)]):c.drawPath(poly(spline([(float(a),float(z)) for a,z in L],16),False),ln(d,9))
    c.restore();e=bl(t,1.5,4.3,7.4,10.2,13.);sq={'smug':.5,'sly':.55,'happy':.0,'lose':.35}.get(mood,0)
    for q in(-1,1):
        if mood=='happy':c.drawPath(poly(spline([(q*48-24,-8),(q*48,-32),(q*48+24,-8)],12),False),ln('17152E',9));continue
        c.save();c.translate(q*48,-14);O2=ell(0,0,27,32*(1-.92*e)+.5);c.drawPath(O2,pt('FFFFFF'));c.clipPath(O2,skia.ClipOp.kIntersect,True);c.drawCircle(look[0]*11,look[1]*13,14,pt('17152E'));c.drawCircle(look[0]*11+5,look[1]*13-5,4.5,pt('FFFFFF'));sq and c.drawRect(skia.Rect.MakeXYWH(-40,-40,80,14+34*sq),pt(h));c.restore()
        a=dict(smug=-8*q,sly=-12*q,lose=12*q).get(mood,0);sq and c.drawLine(q*48-26,-24-a*q*1.+(-6 if mood=='lose' else 0),q*48+26,-24+a*q*1.+(-6 if mood=='lose' else 0),ln(d,8)) if 0 else None
        w=dict(smug=(-34,-28),sly=(-24,-42),lose=(-54,-34),think=(-62,-56)).get(mood,(-56,-56));c.drawLine(q*22,w[0] if mood!='think' or q>0 else w[0]+12,q*78,w[1] if mood!='think' or q>0 else w[1]+12,ln('17152E',8))
    M=dict(happy=[(-34,30),(0,40),(34,30),(20,64),(-20,64)],).get(mood)
    if M:c.drawPath(smooth(M,40),pt('5A1A34'));c.drawPath(ell(0,60,14,7),pt('E0536E'))
    else:c.drawPath(poly(spline(dict(smug=[(-30,38),(6,50),(38,28)],sly=[(-26,40),(10,48),(40,26)],lose=[(-26,56),(0,42),(26,56)],think=[(-14,46),(6,42),(24,46)]).get(mood,[(-26,40),(0,50),(26,40)]),14),False),ln('5A1A34',8))
    c.restore();c.restore()
def tub(c,x,y,w,h,k=1.,bg='FFFFFF'):panel(c,x,y,w,h,k,bg)
TELL={10:'SLOWER WITH THE WORDS? BRAIN. JUST AS FAST? YOU.',9:'LEFT OR RIGHT? BRAIN. NEITHER? YOU.',8:'A OR B? BRAIN. NEITHER? YOU.',7:'BEHIND OR AHEAD? BRAIN. IN LINE? YOU.',6:'NEW COLORS? BRAIN. EMPTY PAGE? YOU.',5:'DOT VANISHED? BRAIN. DOT STAYED? YOU.',4:'TOWN MOVED? BRAIN. TOWN STILL? YOU.',3:'MISSED IT? BRAIN. FOUND IT IN TIME? YOU.',2:'LOST A SPOT? BRAIN. SAW ALL TWELVE? YOU.',1:'MISSED THE PENGUIN? BRAIN. SAW IT? YOU.'}
def score(c,t,n,mood='smug'):
    """who gets the point of round n? The video cannot know, so both sides stay a question"""
    dots(c,*(('CDE8C2','BFDFB2'),('CFE3F2','C0D7EA'),('F7C9B8','F3B9A4'),('F2E2B8','EAD6A2'),('D9C9F0','CDBBE8'))[n%5],t);panel(c,960,330,1120,330,back(t/.35));e=t>.25
    if e:
        text(c,'ROUND %d OF 10'%(11-n),960,262,70,NV)
        for i in range(10):
            q=back((t-.25-.03*i)/.25);x=960-450+100*i;on=i<11-n;c.save();c.translate(x,380);c.scale(q,q);c.drawCircle(0,0,38,pt(YE if on else 'DDE2EE'));i==10-n and c.drawCircle(0,0,46+3*sin(t*5),ln(RD,7));text(c,str(10-i),0,17,48,NV if on else '9AA3BC');c.restore()
        text(c,TELL[n],960,472,44,NV,a=sm((t-.6)/.3))
    brain(c,1420,790,1.05,t,mood,(-.6,.2));me(c,'sc%d'%n,t,480,g=1040,s=1.12,curious=(0.,(.5,.4,.8)),head=.06);label(c,'YOU',480,572,t-.5,60,bg=YE);label(c,'YOUR BRAIN',1420,560,t-.65,60,bg='F49AB0');k=back((t-.8)/.3);k>0 and (c.save(),c.translate(950,780),c.rotate(5*sin(t*3)),c.scale(k,k),c.drawCircle(0,0,104,pt(YE)),c.drawCircle(0,0,86,ln('C98A1C',7)),text(c,'1',0,58,170,NV),c.restore())
# ------------------------------------------------ 10: both sets of twelve come from ROW
INK=[('RED','E0363C'),('GREEN','2E9E4F'),('BLUE','2F6FE0'),('ORANGE','F08A1C'),('PURPLE','8B45C4')]
ROW=[0,2,1,4,3,1,0,3,4,2,3,1];WORD=[2,1,3,0,4,0,4,2,3,0,1,4]
assert all(a!=b for a,b in zip(ROW,WORD)) and all(a!=b for a,b in zip(ROW,ROW[1:]))
RX=lambda i:300+440*(i%4);RY=lambda i:330+270*(i//4)
def squares(c,k=99.):
    for i,q in enumerate(ROW):
        e=back(k*9-i*.75) if k<99 else 1
        if e>0:c.save();c.translate(RX(i),RY(i));c.scale(e,e);rr(c,-95,-95,190,190,22,pt(INK[q][1]));c.restore()
def words(c,k=99.):
    for i,q in enumerate(ROW):
        e=back(k*9-i*.75) if k<99 else 1
        if e>0:c.save();c.translate(RX(i),RY(i));c.scale(e,e);text(c,INK[WORD[i]][0],0,50,146,INK[q][1]);c.restore()
def warm(c,k=99.):
    for i,(wd_,q) in enumerate((('BLUE',0),('GREEN',4),('RED',2),('ORANGE',1))):
        e=back(k*6-i*.8) if k<99 else 1
        if e>0:c.save();c.translate(560+800*(i%2),420+300*(i//2));c.scale(e,e);text(c,wd_,0,76,230,INK[q][1]);c.restore()
# ------------------------------------------------ 8: the board. A lies in the light, B in the full shadow; both are GY
GY='787878';LW='C4C4C4';SD='474747';N8=6
def bp(i,j):
    """corner (i,j) of the board on the screen, i to the right, j to the back"""
    u=i/N8;w=j/N8;z=1/(1+.42*w);return (960+(u-.5)*1560*z+(-10),950-820*(w*1.42*z)*.93)
def tile(i,j):return poly([bp(i,j),bp(i+1,j),bp(i+1,j+1),bp(i,j+1)])
def mid8(i,j):return tuple(np.mean([bp(i,j),bp(i+1,j),bp(i+1,j+1),bp(i,j+1)],0))
A8=(1,3);B8=(2,1)
dark8=lambda i,j:(i+j)%2==0
assert dark8(*A8) and not dark8(*B8)
def board8(c,t,bridge=0.,names=True):
    c.drawPaint(pt('DDE6D8'));P0=[bp(0,0),bp(N8,0),bp(N8,N8),bp(0,N8)];b=[(x,y+46) for x,y in P0[:2]];c.drawPath(poly([P0[0],P0[1],b[1],b[0]]),pt('5E6A58'))
    for i in range(N8):
        for j in range(N8):c.drawPath(tile(i,j),pt(GY if dark8(i,j) else LW))
    c.save();c.clipPath(poly(P0),skia.ClipOp.kIntersect,True);c.saveLayer(None,None)
    for i in range(N8):
        for j in range(N8):c.drawPath(tile(i,j),pt(SD if dark8(i,j) else GY))
    m=skia.Paint(AntiAlias=True,Color=col('000000'),BlendMode=skia.BlendMode.kDstIn,MaskFilter=None);m.setImageFilter(skia.ImageFilters.Blur(15,15));Z=smooth([bp(5.2,3.4),bp(4.4,4.1),bp(3.4,3.2),bp(1.35,2.15),bp(1.0,1.5),bp(1.35,.55),bp(2.3,.45),bp(3.6,.75),bp(5.0,2.0),bp(5.6,2.7)],90);c.drawPath(Z,m);c.restore();c.restore()
    x,y=bp(5.05,3.0);x+=20;fill(c,poly([(x-140,y-20),(x-140,y-430),(x+140,y-430),(x+140,y-20)]),'4FA874',0,.0);c.drawPath(ell(x,y-20,140,44),pt('4FA874'));c.save();q_=skia.Path();q_.addRect(skia.Rect.MakeXYWH(x-140,y-430,280,410));q_.addPath(ell(x,y-20,140,44));q_.setFillType(skia.PathFillType.kWinding);c.clipPath(q_,skia.ClipOp.kIntersect,True);[c.drawRect(skia.Rect.MakeXYWH(x+q,y-430,400,480),pt('3A8A5C',.3)) for q in(10,60,100)];c.restore();c.drawPath(ell(x,y-430,140,44),pt('7FCB9C'))
    ax,ay=mid8(*A8);bx,by=mid8(*B8)
    if bridge>0:
        ex_,ey_=lerp(ax,bx,bridge),lerp(ay,by,bridge);v=nz(np.array([bx-ax,by-ay]));n=np.array([-v[1],v[0]])*44;c.drawPath(poly([(ax+n[0],ay+n[1]),(ex_+n[0],ey_+n[1]),(ex_-n[0],ey_-n[1]),(ax-n[0],ay-n[1])]),skia.Paint(AntiAlias=True,Color=col(GY)))
    if names:text(c,'A',ax-78,ay+20,62,'FFFFFF');text(c,'B',bx+84,by+22,62,'FFFFFF')
# ------------------------------------------------ 7: pointer and mark. The mark exists for one frame a second and lies on the pointer's own line
DG=5.25;P7=24;K7=14;C7=(960,560)
def dial(c,n,hold=None,line=False,mark=None):
    """n = picture number. In picture K7, K7+24, ... the mark is drawn, at the pointer's angle in that same picture"""
    c.drawPaint(pt('23305E'));x,y=C7;c.drawCircle(x,y,452,pt('2C3B70'));c.drawCircle(x,y,452,ln('3A4A84',6));a=(n if hold is None else hold)*DG;c.save();c.translate(x,y);c.rotate(a)
    rr(c,120,-13,170,26,13,pt(CY))
    if (hold is None and n%P7==K7) if mark is None else mark:rr(c,310,-13,100,26,13,pt('FFF3C4'))
    if line:c.drawLine(-430,0,430,0,ln('FF5B4D',5))
    c.restore();c.drawCircle(x,y,17,pt('FFFFFF'));c.drawCircle(x,y,7,pt(NV))
# ------------------------------------------------ 6: the balloon
NEG=('28B9C4','5B62E6','C04AC0','3E86E8');POS=('E0483A','F2C230','4FAE4A','E8892E')
def balloon(c,x,y,s,H,t=0.):
    G(c,x,y,s);O=smooth([(0,-330),(170,-290),(262,-160),(250,0),(150,150),(66,232),(-66,232),(-150,150),(-250,0),(-262,-160),(-170,-290)],110);c.save();c.clipPath(O,skia.ClipOp.kIntersect,True);c.drawPaint(pt(H[0]))
    for a,b,h in((-1.,-.62,H[0]),(-.62,-.24,H[1]),(-.24,.24,H[2]),(.24,.62,H[1]),(.62,1.,H[0])):
        L=[(a*262*w,z) for z,w in((-340,.05),(-290,.65),(-160,1.),(0,.95),(150,.57),(240,.26))];R=[(b*262*w,z) for z,w in((240,.26),(150,.57),(0,.95),(-160,1.),(-290,.65),(-340,.05))];c.drawPath(poly(spline(L,30).tolist()+spline(R,30).tolist()),pt(h))
    c.restore();[c.drawLine(q*58,232,q*46,310,ln(H[3],7)) for q in(-1,-.3,.3,1)];rr(c,-60,308,120,86,14,pt(H[3]));c.restore()
def fix(c,x=960,y=540,r=9):c.drawCircle(x,y,r+7,pt('FFFFFF'));c.drawCircle(x,y,r,pt('17152E'))
# ------------------------------------------------ 5: cross and dot
X5,D5,Y5=345,1515,560
def blind(c,k=1.):
    c.drawPaint(pt('FFF3D6'));c.drawLine(X5-46,Y5,X5+46,Y5,ln('17152E',16));c.drawLine(X5,Y5-46,X5,Y5+46,ln('17152E',16));c.drawCircle(D5,Y5,68*k,pt(RD))
# ------------------------------------------------ 4: spiral and town
ARM=4;RPS=.42                                      # 4 arms x 0.42 turns = 1.7 light-dark changes a second at any place
def spiral(c,t):
    c.drawPaint(pt('F3E7C8'));c.save();c.translate(960,540);c.rotate(-360*RPS*t);th=np.linspace(0,2*pi*1.5,150);k=1180/th[-1]
    for i in range(ARM):
        a=2*pi*i/ARM;w=pi/ARM;o=np.stack([k*th*np.cos(th+a),k*th*np.sin(th+a)],1);q=np.stack([k*th*np.cos(th+a+w),k*th*np.sin(th+a+w)],1);c.drawPath(poly(np.concatenate([o,q[::-1]]).tolist()),pt('2F5F8E'))
    c.restore();c.drawCircle(960,540,20,pt('FFFFFF'));c.drawCircle(960,540,11,pt(RD))
def town(c):
    """a still picture: no time goes in here"""
    g=np.random.default_rng(8);sky(c,[(0,'8CC4E4'),(300,'BFE0EC'),(620,'F3E3C4')])
    for x,y,s in((260,170,1.),(640,110,.7),(1330,150,.9),(1690,300,.8)):cloud(c,x,y,s,'FFFFFF',.95,int(x))
    c.drawPath(smooth([(-200,720),(200,520),(620,600),(960,500),(1400,610),(1800,500),(2150,700),(2100,1100),(-200,1100)],90),pt('8DB67A'))
    for row in range(5):
        y=640+row*105;s=.62+.17*row
        for i in range(17-2*row):
            x=(i-.5*(16-2*row))*(122+34*row)+960+(row%2)*50+g.uniform(-14,14);w=g.uniform(92,120)*s;h=g.uniform(86,150)*s
            if abs(x-960)<150+20*row and row<4:continue
            k=('F2D7A8','E9B88C','F6E9CE','D9A07C','E6C7B0')[g.integers(5)];r=('B8503E','9A4A44','C26A48')[g.integers(3)];rect(c,x-w/2,y-h,w,h+200,k);c.drawPath(poly([(x-w/2-9*s,y-h),(x,y-h-58*s),(x+w/2+9*s,y-h)]),pt(r));[rr(c,x+q*w*.24-9*s,y-h+24*s+34*s*z,18*s,24*s,3,pt('4A5A7E' if g.uniform()>.3 else 'FFD879')) for q in(-1,1) for z in range(2)]
    rect(c,868,300,184,560,'EBD3A2');rect(c,868,300,60,560,'F6E4BC');[rect(c,860,y,200,16,'C9A36C') for y in(430,600,760)];c.drawPath(poly([(846,304),(960,70),(1074,304)]),pt('A8463C'));c.drawPath(poly([(846,304),(960,70),(906,304)]),pt('C25A4A'));c.drawLine(960,70,960,20,ln('6B4A34',7));c.drawPath(poly([(963,22),(1022,38),(963,56)]),pt(YE))
    c.drawCircle(960,372,48,pt('FFFFFF'));c.drawCircle(960,372,48,ln('6B4A34',8));c.drawLine(960,372,960,342,ln(NV,7));c.drawLine(960,372,982,384,ln(NV,7))
    for y in(500,670):[(rr(c,x-20,y,40,74,20,pt('5A5470'))) for x in(920,1000)]
    rect(c,-10,1040,1940,60,'C9B08A');c.drawCircle(960,540,16,pt('FFFFFF'));c.drawCircle(960,540,9,pt(RD))
# ------------------------------------------------ 3: the room; lamp = the only thing that changes
def room3(c,lamp=True):
    g=np.random.default_rng(3);c.drawPaint(pt('BFD6CE'));[rect(c,i*120,0,58,760,'B4CDC4') for i in range(17)];rect(c,0,760,1920,330,'B98A5E');[rect(c,0,800+i*62,1920,5,'A5784E') for i in range(5)];rect(c,0,744,1920,24,'FFF4E2')
    rr(c,92,120,330,400,10,pt('FFFFFF'));rr(c,112,140,290,360,6,pt('9ED0EA'));c.drawPath(poly([(112,500),(112,400),(210,330),(300,410),(402,350),(402,500)]),pt('6FAE72'));rect(c,250,140,14,360,'FFFFFF');rect(c,112,312,290,14,'FFFFFF');[c.drawPath(smooth([(q-44,96),(q+44,96),(q+36,330),(q+52,560),(q-44,560),(q-30,330)],50),pt('D9715E')) for q in(78,436)];rr(c,30,84,452,20,10,pt('7A4A32'))
    for x,y,w,h,k in((560,150,210,150,'F2C230'),(800,120,130,170,'8E6BC0'),(960,190,180,120,'4E9FD0')):rr(c,x,y,w,h,6,pt('6B4A34'));rr(c,x+12,y+12,w-24,h-24,3,pt('FFF6E2'));c.drawPath(ell(x+w/2,y+h/2+6,w*.24,h*.24),pt(k));c.drawPath(poly([(x+18,y+h-16),(x+w*.4,y+h*.55),(x+w*.66,y+h-16)]),pt(dk(k,.2)))
    rr(c,1210,120,420,640,10,pt('8A5C3C'));rr(c,1226,136,388,608,6,pt('6E472E'))
    for r in range(4):
        y=136+r*152;rect(c,1226,y+140,388,14,'8A5C3C');x=1236
        while x<1590:
            w=int(g.integers(18,38));h=int(g.integers(84,126))
            if r==1 and 1380<x<1500:x+=40;continue
            rr(c,x,y+140-h,w,h,3,pt(('E0453A','3F63C9','F2C230','8B45C4','2E9E4F','F4EBD8','E8892E')[int(g.integers(7))]));x+=w+3
    c.drawCircle(1440,392,34,pt('E8C27A'));c.drawPath(ell(1440,424,40,9),pt('6B4A34'));fill(c,smooth([(520,900),(500,700),(560,590),(1010,590),(1070,700),(1050,900)],60),'5E7FBF',14,.2);[rr(c,x,650,230,150,34,pt('7396D2')) for x in(562,786)];rr(c,470,680,92,220,36,pt('4F6FAE'));rr(c,1012,680,92,220,36,pt('4F6FAE'));rr(c,600,668,110,100,22,pt('F2C230'));rr(c,880,664,116,104,22,pt('E77C5A'));[rect(c,x,896,26,40,'4A3226') for x in(520,1030)]
    c.drawPath(ell(820,1000,520,62),pt('D8697A'));c.drawPath(ell(820,1000,450,48),pt('F0C9A8'));rr(c,620,868,400,26,10,pt('7A4A32'));[c.drawLine(x,892,x+q,1000,ln('7A4A32',14)) for x,q in((650,-14),(990,14))];rr(c,690,812,56,58,8,pt('FFFFFF'));c.drawCircle(748,840,15,ln('FFFFFF',8));rr(c,800,846,130,22,4,pt('2E9E4F'));rr(c,812,826,110,20,4,pt('E0453A'));fill(c,smooth([(944,850),(956,824),(1000,824),(1010,850),(994,868),(960,868)],30),'F08A1C',4,.2)
    fill(c,poly([(220,960),(330,960),(350,820),(200,820)]),'E07A4F',8,.2);[c.drawPath(smooth([(275,826),(275+q*70,700),(275+q*130,560+abs(q)*70),(275+q*40,760)],36),pt(('3E9458','57AD62')[i%2])) for i,q in enumerate((-1,-.55,-.1,.4,.85,1.1))]
    fill(c,smooth([(1330,960),(1318,900),(1370,858),(1450,862),(1500,910),(1494,960)],50),'5A5468',8,.2);fill(c,smooth([(1300,880),(1304,826),(1322,850),(1356,850),(1374,826),(1380,884),(1340,912)],40),'5A5468',6,.2);[c.drawPath(ell(q,874,6,8),pt(YE)) for q in(1324,1354)];c.drawPath(tube(spline([(1490,946),(1560,940),(1584,890)],14),9),pt('5A5468'))
    rr(c,1690,560,190,390,12,pt('9A6B46'));[(rr(c,1706,y,158,104,8,pt('B07E56')),c.drawCircle(1785,y+52,9,pt(YE))) for y in(580,700,820)];c.drawCircle(1740,520,40,pt('FFFFFF'));c.drawCircle(1740,520,40,ln('E0453A',8));c.drawLine(1740,520,1740,496,ln(NV,5));c.drawLine(1740,520,1756,528,ln(NV,5));rr(c,1810,470,46,92,12,pt('4E9FD0'));[c.drawPath(ell(1833+q*22,446-abs(q)*-6,15,20),pt(h)) for q,h in((-1,'E77C8A'),(0,YE),(1,'E77C8A'))]
    if lamp:LMP(c)
LX,LY=1150,560
def LMP(c):c.drawPath(ell(LX,948,58,14),pt('3A3446'));c.drawLine(LX,940,LX,470,ln('3A3446',14));fill(c,poly([(LX-52,330),(LX+52,330),(LX+92,480),(LX-92,480)]),'F6D98A',12,.16)
ON3,OFF3=18,6                                      # 0.75 s picture, 0.25 s even gray: one light change a second
GAP='A3A3A3'
def flick(c,n):
    q=n%(2*(ON3+OFF3))
    if q<ON3:room3(c,True)
    elif q<ON3+OFF3 or q>=2*ON3+OFF3:c.drawPaint(pt(GAP))
    else:room3(c,False)
# ------------------------------------------------ 2: twelve soft spots
_sp=[None]
def spots(c,dot=True):
    if _sp[0] is None:
        yy,xx=np.mgrid[0:1080,0:1920].astype(np.float32);b=np.array([214,212,206],np.float32);o=np.repeat(b[None,None],1080,0).repeat(1920,1)
        for i in range(12):
            a=2*pi*i/12+.26;x,y=960+690*cos(a),540+372*sin(a);m=np.exp(-((xx-x)**2+(yy-y)**2)/2/62**2)[...,None];k=np.array(((235,186,196),(184,208,235),(176,222,168))[i%3],np.float32);o=o*(1-m*.85)+k*m*.85
        o+=np.random.default_rng(1).uniform(-.5,.5,o.shape[:2])[...,None];a=np.dstack([np.clip(np.rint(o),0,255).astype(np.uint8),np.full((1080,1920),255,np.uint8)]);_sp[0]=skia.Image.fromarray(a,colorType=skia.kRGBA_8888_ColorType)
    c.drawImage(_sp[0],0,0);dot and fix(c)
def phone(c,x,y,s,r=0.):
    c.save();c.translate(x,y);c.rotate(r);c.scale(s,s);rr(c,-190,-96,380,192,24,pt('23263A'));rr(c,-166,-82,332,164,8,pt('FFF3D6'));c.drawLine(-126,0,-94,0,ln('17152E',6));c.drawLine(-110,-16,-110,16,ln('17152E',6));c.drawCircle(108,0,13,pt(RD));c.restore()
