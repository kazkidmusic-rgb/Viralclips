from y import *
# ================================================================ 6
card(ve(60)+.35,6)
OUT6=ve(65)+.35                                    # the balloon goes; from here only gray and one dot
@shot(v(61)-.2)
def neg(c,t,T):
    if T<OUT6:
        c.drawPaint(pt(PG));balloon(c,960,480,1.22,NEG);T>v(63)-.1 and fix(c,960,480);label(c,'THE WRONG COLORS',560,110,t-.4 if T<v(62)+1.6 else -1,66,bg=YE);label(c,'LOOK AT THE DOT',560,110,T-v(63) if T<v(64)-.1 else -1,66,bg=YE);label(c,'OR LOOK AWAY AND SKIP',560,110,T-v(64) if T<ve(64)+.6 else -1,58)
        if T>ve(64):k=(T-ve(64))/(OUT6-ve(64));c.drawPath(skia.Path().addArc(skia.Rect.MakeLTRB(960-34,446,960+34,514),-90,360*k),ln('FFFFFF',6,.9))
    else:c.drawPaint(pt(PG));fix(c,960,480)
@shot(v(69)-.2)
def opposite(c,t,T):
    b=v(70)-.1;dots(c,'E9E4DA','DED8CC',t);k=sm((T-b-.4)/1.);c.save();c.translate(560,520);c.scale(.86,.86);c.translate(-960,-520);balloon(c,960,520,1.1,NEG);c.restore();label(c,'WHAT WAS THERE',560,990,t-.3,54);panel(c,1290,530,620,740,back((T-b)/.35),PG);T>b+.3 and (c.save(),c.translate(1290,510),c.scale(.9,.9),c.saveLayerAlpha(None,int(255*.75*k)),balloon(c,0,0,1.1,POS),c.restore(),c.restore());label(c,'WHAT YOU MAY SEE FOR A MOMENT',1290,960,T-b-.6,48,bg=YE);label(c,'YOUR EYES GOT USED TO THESE COLORS',800,130,t-.6 if T<b else -1,62,bg=YE)
    T>b+.6 and [arrow(c,(850,520),(950,520),RD,sm((T-b-.6)/.4))]
@shot(v(71)-.2)
def s6(c,t,T):score(c,t,6,'think')
# ================================================================ 5
card(ve(72)+.35,5)
@shot(v(73)-.2)
def half(c,t,T):
    dots(c,'F7C9B8','F3B9A4',t);panel(c,960,480,900,430,back((t-.05)/.35))
    if t>.3:text(c,'BRAIN',760,390,76,'D66E8C');text(c,'YOU',1170,390,76,'C98A1C');c.drawLine(960,320,960,640,ln('D5DAE6',7));z=1+.08*sin(t*6);[(c.save(),c.translate(x,540),c.scale(z,z),text(c,'?',0,72,220,NV),c.restore()) for x in(760,1170)]
    brain(c,360,800,1.1,t,'smug',(.8,-.2));me(c,'ha',t,1560,g=1040,s=1.4,f=-1,focus=(0.,(.3,.3,1.)));label(c,'HALFWAY',800,130,t-.1,90,bg=YE)
@shot(v(75)-.2)
def howto(c,t,T):
    a=v(76)-.1;b=v(77)-.1;dots(c,'CDE8C2','BFDFB2',t);label(c,'TIME TO MOVE',800,130,t if T<a else -1,84,bg=YE);label(c,'FULL SCREEN, PHONE SIDEWAYS',800,130,T-a if T<wd(76,'and hold') else -1,72,bg=YE);label(c,'ARM’S LENGTH',800,130,T-wd(76,'and hold') if T<b else -1,80,bg=YE);label(c,'COVER YOUR LEFT EYE',800,130,T-b,80,bg=YE)
    if T<b:
        h=T-t;q=a-h;w=wd(76,'and hold')-h;me(c,'hw',t,470,s=1.75,arm=((60,-80),(q,.4,(70,-120)),(w,.5,(112,-112))),gaze=(1,0),curious=(0.,(q,.4,.6)));k=sm((T-w-h)/.5);x=lerp(626,726,k);phone(c,lerp(1240,1240,k),560,1.7*back((t-.1)/.4),-90*(1-sm((T-a-.4)/.7)));rr(c,x,408,17,110,6,pt('23263A'));T>w+h and (c.drawLine(560,600,722,600,ln(RD,7)),c.drawLine(560,580,560,620,ln(RD,7)),c.drawLine(722,580,722,620,ln(RD,7)))
    else:
        u=T-b;c.translate(0,56);fill(c,smooth([(760,1080),(770,830),(1150,830),(1160,1080)],40),'FFC93B',14,.2);[c.drawPath(ell(960+q*196,520,30,48),pt(dk('E9A57C',.1))) for q in(-1,1)];fill(c,smooth([(770,420),(800,300),(960,262),(1120,300),(1150,420),(1130,640),(1040,760),(960,784),(880,760),(790,640)],80),'E9A57C',14,.14);fill(c,smooth([(752,470),(766,300),(860,214),(1000,200),(1130,268),(1168,470),(1110,400),(960,350),(820,392)],70),'5B2A86',12,.2);c.drawPath(poly(spline([(904,676),(960,694),(1016,676)],12),False),ln('8A4A3A',10));c.drawPath(poly(spline([(960,520),(980,590),(950,600)],10),False),ln(dk('E9A57C',.3),8));e=bl(u,.9,3.2)
        c.drawPath(ell(874,510,38,30*(1-.9*e)+1),pt('FFFFFF'));e<.5 and (c.drawCircle(874,510,19,pt('3B7A57')),c.drawCircle(874,510,10,pt('17152E')));c.drawPath(ell(1046,510,38,30),pt('FFFFFF'));c.drawCircle(1046,510,17,pt('3B7A57'));k=sm((u-.35)/.45);c.save();c.translate(0,(1-k)*560);fill(c,smooth([(960,560),(975,450),(1040,420),(1130,440),(1150,560),(1090,620),(1000,612)],50),'E9A57C',10,.2);[c.drawLine(1000+34*i,452,990+34*i,560,ln(dk('E9A57C',.25),5)) for i in(1,2,3)];fill(c,tube([(1090,600),(1250,900),(1300,1120)],[52,58,64],14),'FFC93B',10,.2);c.restore();label(c,'YOUR LEFT',1370,520,u-.7,52);label(c,'YOUR RIGHT',560,520,u-.9,52);label(c,'LIKE LOOKING IN A MIRROR',960 if 0 else 420,960,u-1.1,44) if 0 else None
B5=v(78)-.2
@shot(B5)
def spot(c,t,T):
    blind(c,1.);label(c,'ONLY LOOK AT THE CROSS',960,150,T-v(78)-.2 if T<ve(78)+.2 else -1,64,bg=YE);label(c,'SLOWLY CLOSER. STOP WHEN THE DOT IS GONE.',960,150,T-v(79)-.2 if T<ve(79)+3.5 else -1,60,bg=YE)
@shot(v(80)-.2)
def eyeball(c,t,T):
    a=v(81)-.1;b=v(82)-.1;d=v(83)-.1
    if T<d:
        dots(c,'CFE3F2','C0D7EA',t);me(c,'ey',t,480,s=1.75,awe=(0.,(.2,.3,1.),(a-T+t+1.6,.4,0.)),joy=(0.,(a-T+t+1.6,.4,.9)),head=(0.,(.2,.3,-.06)),gaze=(1,-.1));phone(c,1250,540,2.1*back((t-.1)/.35));k=sm((t-.9)/.5);c.drawCircle(1250+108*2.1,540,30,pt('FFF3D6',k));c.drawPath(ell(1250+227,540,46),ln(RD,7,k*(.6+.4*sin(t*4))));label(c,'YOUR BLIND SPOT',800,130,T-wd(81,'your blind') if T<b else -1,84,bg=YE);label(c,'THERE ALL DAY LONG',800,130,T-b,76,bg=YE)
    else:
        u=T-d;w=wd(83,"there's a place")-.1;n=wd(83,'the nerve')-.1;dots(c,'2A2A5E','33336E',t);fill(c,ell(760,580,330),'FFF3E6',16,.12);c.drawPath(ell(760,580,296),pt('F7C9B8'));c.drawPath(skia.Path().addArc(skia.Rect.MakeLTRB(760-310,270,760+310,890),-118,236),ln('E0705A',26));c.save();c.clipPath(ell(760,580,330),skia.ClipOp.kIntersect,True);c.drawPath(ell(452,580,76,150),pt('BFE3F0'));c.drawPath(ell(520,580,34,96),pt('3B7A57'));c.drawPath(ell(530,580,22,44),pt('17152E'));c.restore();k=sm((T-n)/.8)
        by_=690;c.save();c.clipRect(skia.Rect.MakeXYWH(1040,500,(60 if k>0 else 0)+760*k,520));c.drawPath(tube([(1052,by_),(1200,730),(1380,760),(1560,700)],[46,42,40,38],30),pt('F2C230'));c.restore();c.drawCircle(1046,by_-6,34,pt('2A2A5E'));T>w and c.drawPath(ell(1046,by_-6,62+6*sin(t*5)),ln('FF5B4D',11,sm((T-w)/.3)));T>n+.4 and brain(c,1640,600,.95,t,'smug',(-1,.2),k=back((T-n-.4)/.35));label(c,'NO VIEW HERE',1130,860,T-w-.2,58,bg=YE);label(c,'THE NERVE',1330,640,T-n-.2,54);label(c,'ONE EYE, CUT IN HALF',560,130,u-.3,56)
@shot(v(84)-.2)
def cover(c,t,T):
    b=v(85)-.1;dots(c,'2A2A5E','33336E',t)
    for i,(x,h) in enumerate(((560,CY),(800,YE))):
        on=not(i==1 and T>b);c.drawPath(ell(x+60*(1 if i==0 else -1)*0,430,290,230),pt(h,.30 if on else .05));c.drawPath(ell(x,430,290,230),ln(h,7,1. if on else .25))
    [c.drawCircle(x,900,58,pt('FFFFFF')) or c.drawCircle(x,888,26,pt('3B7A57')) or c.drawCircle(x,888,13,pt('17152E')) for x in(560,)];T<b and (c.drawCircle(800,900,58,pt('FFFFFF')),c.drawCircle(800,888,26,pt('3B7A57')),c.drawCircle(800,888,13,pt('17152E')));T>=b and c.drawLine(745,900,855,900,ln('E9A57C',14))
    k=sm((T-wd(85,'fills the gap'))/.8);c.drawCircle(400,440,44,pt('2A2A5E',1-k));c.drawPath(ell(400,440,48),ln('FF5B4D',8,.9));brain(c,1420,600,1.5,t,'think' if k<.5 else 'smug',(-1,-.3),up=T>wd(85,'fills the gap')-.3);label(c,'THE OTHER EYE COVERS THE GAP',800,100,t-.4 if T<b else -1,62,bg=YE);label(c,'NOW YOUR BRAIN FILLS IT IN',800,100,T-wd(85,'your brain'),62,bg=YE)
@shot(v(86)-.2)
def bigscreen(c,t,T):
    b=v(87)-.1;room(c,'D8E6EE','B9805A',820,'CBDCE6');u=T-b;w=lerp(300,560,sm(u/.8));x=1390;rr(c,x-w/2,470-w*.29,w,w*.58,14,pt('23263A'));rr(c,x-w/2+14,470-w*.29+14,w-28,w*.58-28,6,pt('FFF3D6'));c.drawLine(x-w*.32-14,470,x-w*.32+14,470,ln('17152E',7));c.drawLine(x-w*.32,456,x-w*.32,484,ln('17152E',7));c.drawCircle(x+w*.31,470,w*.035,pt(RD));rr(c,1180,800,420,60,10,pt('7A4A32'));rr(c,x-14,470+w*.28,28,800-470-w*.28,4,pt('23263A'));d=v(87)-T+t
    ex(c,('bs',1),t,900,w=(0,560,d+1.,d+4.2),g=1010,s=1.5,f=-1,D=12,pose=P(curious=.5,bl=(1.4,4.))) if 0 else me(c,'bs',t,lerp(1010,430,sm((u-.8)/2.4)) if 0 else 430,g=1010,s=1.5,curious=(0.,(.3,.4,.8)));label(c,'BIG SCREEN? MUCH FARTHER BACK',800,130,T-b,66,bg=YE);T>b+1. and (c.drawLine(560,930,560+(x-w/2-600)*sm((u-1.)/.8),930,ln(RD,9)));label(c,'NO LUCK? SLOWER.',800,130,t-.3 if T<b else -1,72,bg=YE)
@shot(ve(87)+.35)
def s5(c,t,T):score(c,t,5,'think')
# ================================================================ 4
card(ve(87)+2.75,4)
SW=v(92)-.15                                       # the spiral stops, the still town is there
@shot(v(88)-.2)
def whirl(c,t,T):spiral(c,t)
@shot(SW)
def still(c,t,T):town(c)
@shot(v(98)-.2)
def moves(c,t,T):
    b=v(99)-.1;dots(c,'2A2A5E','33336E',t);k=sm((T-b)/.5);brain(c,1430,640,1.6,t,'think' if T<b else 'happy' if T>wd(99,'the other way') else 'think',(-1,0));c.save();c.clipPath(ell(560,560,310),skia.ClipOp.kIntersect,True);c.translate(560-960*.6,560-540*.6);c.scale(.6,.6);spiral(c,min(t,b-T+t));c.restore();c.drawCircle(560,560,310,ln('FFFFFF',12));label(c,'WATCHES FOR MOVEMENT',800,130,t-.5 if T<b else -1,66,bg=YE);a=T-wd(99,'the other way');label(c,'SWINGS THE OTHER WAY',800,130,a,66,bg=YE)
    a>0 and [c.drawPath(skia.Path().addArc(skia.Rect.MakeLTRB(560-360,200,560+360,920),q*180+20+t*40,110),ln(YE,16)) for q in(0,1)]
@shot(v(100)-.2)
def s4(c,t,T):score(c,t,4,'happy')
