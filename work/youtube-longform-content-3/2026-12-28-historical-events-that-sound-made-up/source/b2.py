from h6 import *
A=lambda i:v(i)-.1
# ================================================================ 7 patents
card(ve(30)+.95,7)
@shot(v(31)-.2)
def ashes(c,t,T):
    b=wd(31,'in the building')-.1;B=b-T+t
    if T<b:
        room(c,t,'4A4048','534A52','3A2E30',850,170);u=sm((T-wd(31,'set fire')+.2)/1.);[c.drawPath(tube([(1130+(i%4)*120-60*(i//8),842-34*((i//4)%4)),(1130+(i%4)*120+90,842-34*((i//4)%4))],[17,17],6),pt(('8A5E3C','7A5236','96683F')[i%3])) for i in range(16)];rr(c,820,700,170,150,10,pt('6A7080'));rect(c,804,690,202,20,'7E8596');[c.drawCircle(850+i*30,694-6*(i%2),13,pt(('FF8A2E','C9502E')[int(t*2+i)%2 if 0 else i%2])) for i in range(5)];glow(c,905,690,160,'FF8A2E',.35)
        if u>0:fire(c,1200,800,1.5*u,t);fire(c,1390,830,1.9*u,t+1);glow(c,1300,740,480,'FF8A2E',.3*u)
        steam(c,905,660,t,8,60,330,.45,1.,5,40,'A9A2A8');[c.drawCircle(850+(i*37)%110+12*sin(t*3+i),690-((t*70+i*61)%240),4.5*(1-((t*70+i*61)%240)/240),pt('FFB04A')) for i in range(7)];label(c,'HOT ASHES',905,590,t-.6,50) if T<wd(31,'set fire')-.1 else None;label(c,'DECEMBER 15, 1836',800,110,t-.2 if T<wd(31,'hot ashes')-.1 else -1,72);label(c,'HOT ASHES NEXT TO STORED WOOD',800,110,T-wd(31,'hot ashes')+.1,62,bg=YE)
    else:
        u=T-b;patent(c,u);[(rr(c,480+i*170,640,84,130,4,pt('FF9A3E')),fire(c,522+i*170,768,.62,u+i)) for i in(4,5)];steam(c,1290,430,u,9,200,420,.35,1.,3,40,'8E8A9A');plate(c,'PATENT OFFICE',960,322,u-.2,50);[pp(c,'by%d'%i,u,240+i*170,1010+8*i,.98,q,1,awe=.8,fear=.2,arm=((40,-20),(.4+.2*i,.4,(70,-150)))) for i,q in enumerate((LON[0],LON[3]))];pp(c,'by3',u,1690,1015,.98,LON[2],-1,awe=.9,arm=((40,-20),(.7,.4,(100,-130))));label(c,'WASHINGTON',800,110,u,74)
def drawingp(c,x,y,s,r,fn,k=1.):
    if k<=0:return
    G(c,x,y,s*k,r);rr(c,-80,-104,170,220,5,pt(NV,.2));rr(c,-86,-110,170,220,5,pt('FFF8E6'));fn(c);c.restore()
def ic_(i):
    L=lambda z=6:ln('4A5A7A',z)
    return [lambda c:(c.drawCircle(0,0,44,L()),[c.drawLine(0,0,44*cos(a),44*sin(a),L(4)) for a in np.linspace(0,2*pi,9)[:-1]],c.drawLine(44,0,44,70,L())),lambda c:(c.drawRect(skia.Rect.MakeXYWH(-50,-20,100,60),L()),c.drawCircle(-26,52,15,L()),c.drawCircle(26,52,15,L()),c.drawLine(50,-20,64,-60,L())),lambda c:(c.drawPath(poly([(-50,50),(0,-60),(50,50)]),L()),c.drawLine(0,-60,0,50,L(4))),lambda c:guitar(c,0,6,.26)][i%4]
@shot(v(32)-.2)
def lost(c,t,T):
    b=wd(32,'seven thousand')-.1;c.drawPaint(pt('2A2436'));glow(c,960,1080,1100,'FF7A2E',.35);n=0
    for i in range(15):
        x=200+(i%5)*380;y=330+(i//5)*230;k=sm((t-.6-.2*[6,7,11,12,1,4,14,0,9,3,13,8,2,10,5].index(i))/1.1);drawingp(c,x,y+30*k,.86,(-4,3,-2,5,-3)[i%5],ic_(i%3),1-k if k<1 else 0);0<k<1 and fire(c,x,y+100,1.,t+i,sin(k*pi))
    label(c,'10,000 DRAWINGS',800,520,T-wd(32,'ten thousand')+.1,130,bg=YE);label(c,'7,000 MODELS',800,720,T-b,110);label(c,'ESTIMATED LOSSES',800,110,t-.3,62)
WS=lambda c,t:(room(c,t,'B58A5E','BF966A','6E4A34',850,150),window_(c,140,230,250,300,lambda c:rect(c,120,200,300,350,'BFE0EE')),shelf(c,560,400,460,lambda c,x,y,i:(rect(c,x-30,y-44,60,44,('6A7080','C9973E','7A5236')[i%3]),c.drawCircle(x,y-60,15,pt('8E99A8'))),4))
@shot(v(33)-.2)
def copies(c,t,T):
    WS(c,t);table(c,1000,1700,760,1010);B=wd(33,'could help')-T+t;ex(c,('in',1),t,760,g=1010,s=1.5,cols=INV[1],hatless=True,hold=inhand('letter') if t>1. else None,pose=P(focus=.4,joy=(0.,(1.4,.5,.9)),head=(.08,(1.4,.4,-.04)),arm=((120,-40),(1.,.5,(84,-110)),(B,.4,(100,-130)))));[drawingp(c,1150+i*180,686+5*(i%2),.55,(-3,2,-2)[i],ic_(i)) for i in range(3)];label(c,'SOME STILL HAVE A COPY',800,110,t-.9,70,bg=YE)
@shot(v(34)-.2)
def law(c,t,T):
    b=v(35)-.1;room(c,t,'6E7A8A','78848F','5A4638',850,180);B=wd(34,'and inventors')-T+t
    pp(c,'cl',t,1480,1010,1.42,TEL[0],-1,shade=False,smile=.6,arm=((60,-50),(B+1.,.4,(110,-80)),(B+2.2,.4,(60,-50))));desk_(c,1180,1800,850,b=1100);[pp(c,'q%d'%i,t,-240-i*300,1020+i*6,1.42,q,1,w=(0,873,B-.8+.1*i,B+1.9+.1*i),hold=inhand('letter'),focus=.3,joy=.3,arm=((64,-60),(B+2.4+.2*i,.4,(108,-90)))) for i,q in enumerate(INV)]
    if t<B-.6:pcard(c,760,560,1.,t-.3,[('LAW OF 1837',76,'A8432E'),None,('Restore the',60),('patent records',60,None,'FFE38A','patent records',1.6)],back((t-.1)/.35),head='CONGRESS')
    label(c,'THE DRAWINGS COME BACK IN',800,110,t-B if T<b else -1,66);label(c,'FINISHED BY 1847',800,110,T-b,76,bg=YE)
@shot(v(36)-.2)
def sherr(c,t,T):
    b=v(37)-.1;dots(c,'2F5E6E','386878',t);k=back((t-.2)/.4);board(c,620,590,620,800,k,None)
    if k>.7:G(c,620,590,k*.98);rect(c,-262,-352,524,704,'FFF8E6');guitar(c,0,66,.94);text(c,'E. N. SHERR',0,-282,56,'3A3034') if T>wd(36,'by E')-.1 else None;c.restore();label(c,'OUR OWN SKETCH, NOT THE PATENT',620,1022,t-1.,40)
    label(c,'A GUITAR, SAVED',800,110,t-.2 if T<b else -1,74);label(c,'OLD PATENTS GOT A NUMBER WITH AN X',800,110,T-b,56,bg=YE);u=T-wd(36,'now numbered');stamp(c,'6788X',1370,500,u,150,'C8344A',-6);q=T-b
    if q>0:[label(c,s,1370,720+i*110,q-.3-.35*i,60) for i,s in enumerate(('6787X','6789X') if 0 else ('X = NUMBERED LATER',))]
@shot(v(38)-.2)
def notall(c,t,T):
    b=v(39)-.1;c.drawPaint(pt('4A5A70'));[rect(c,60,430+i*260,1800,18,'2E3A4C') for i in range(2)]
    for i in range(24):
        x=130+(i%12)*150;y=430+260*(i//12)
        for r in range(1):
            ok=i not in(3,7,14,20,21);yy=y-0;ok and (rr(c,x-52,yy-200+0,104,200,6,pt(('C9973E','B5835A','A8703E','8A9A7A')[i%4])),rr(c,x-38,yy-150,76,50,4,pt('FFF3DA')))
            not ok and T<b and c.drawRect(skia.Rect.MakeXYWH(x-52,yy-196,104,190),ln_('FFFFFF',6,(18,14),sm((t-.4)/.4)))
    rect(c,-20,860,1960,300,'3A2E30');label(c,'SOME NEVER CAME BACK',800,40+70,t-.2 if T<b else -1,68);label(c,'BACK IN THE FILES: 2,845',800,110,T-wd(39,'2,845')+.1 if '2,845' in J[39]['text'] else T-b,76,bg=YE);ex(c,('ar',1),t,960,g=1050,s=1.3,cols=INV[0],hatless=True,pose=P(curious=(.8,(2.4,.5,0.)),joy=(0.,(2.6,.5,.7)),head=(0.,(3.6,.4,-.1),(5.4,.5,.1),(7.2,.5,-.06)),arm=((40,-20),(.8,.4,(80,-150)),(2.6,.5,(60,-70)),(3.8,.5,(96,-150)),(5.2,.5,(60,-60)),(6.4,.5,(104,-128)),(7.9,.5,(70,-90)),(9.,.5,(100,-140)))))
# ================================================================ 6 1816
card(ve(39)+.95,6)
@shot(v(40)-.2)
def frost16(c,t,T):
    u=sm((T-wd(40,'frost')+.2)/1.6);field16(c,t,u);[corn(c,60+(i%12)*160+40*(i//12),800+110*(i//12),1.,u*(.7+.3*((i*5)%3)/2)) for i in range(24) if not 520<60+(i%12)*160+40*(i//12)<860];pp(c,'fm',t,690,1000,1.4,FRM,1,smile=.4,sad=(0.,(wd(40,'killed')-T+t,.5,.9)),head=(.02,(wd(40,'killed')-T+t,.5,.14)),arm=((40,-20),(wd(40,'killed')-T+t+.4,.5,(80,-60))));label(c,'MAY 1816',800,110,t-.2 if u<=0 else -1,84);label(c,'FROST KILLS THE CROPS',800,110,T-wd(40,'frost'),72,bg=YE)
@shot(v(41)-.2)
def counting(c,t,T):
    b=wd(41,'through winter')-.3;room(c,t,'8A6E54','94785D','5A3E30',850,160);window_(c,150,230,270,320,lambda c:(rect(c,130,200,320,380,'BFD0DE'),c.drawPath(ell(285,560,200,70),pt('8DAA6A'))));shelf(c,1310,440,500,lambda c,x,y,i:sack(c,x,y,.36,tag_=False) if i<(1 if T>b-1.2 else 1) else c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x-40,y-90,80,88),12,12),ln_('FFFFFF',5,(14,12),.8*sm((t-1.8-.2*i)/.3))),5)
    table(c,560,1080,800,1010);[c.drawPath(ell(740+i*110,778,40,14),pt('FFF3DA')) for i in range(3)];pp(c,'fa1',t,470,1010,1.45,FRM,1,sad=(.3,(3.,.5,.8)),arm=((60,-50),(1.4,.4,(92,-80)),(3.4,.5,(60,-90))));pp(c,'fa2',t,1190,1010,1.42,W3,-1,sad=(.2,(3.4,.5,.9)),arm=((50,-50),))
    label(c,'SUMMER HAS TO FEED THEM',800,110,t-.2 if T<b else -1,68);label(c,'ALL THROUGH THE WINTER',800,110,T-b,72,bg=YE)
@shot(v(42)-.2)
def june(c,t,T):
    b=v(43)-.1;d=wd(42,'in Albany')-.1
    if T<d:field16(c,t,1.,sm(t/1.4));snowfall(c,t,110);label(c,'JUNE · SNOW',800,110,t-.2,96,bg=YE);pp(c,'fj',t,690,1000,1.4,FRM,1,awe=.9,arm=((40,-20),(.4,.4,(80,-130))))
    elif T<b:m=Mp(-71.6,43.6,105.,930,580);usmap(c,m);city(c,m,-73.76,42.65,'ALBANY, NEW YORK',T-d,40,74,54);city(c,m,-67.23,44.91,'DENNYSVILLE, MAINE',T-wd(42,'and Dennysville'),-130,-56,54);snowfall(c,t,70);label(c,'SNOW IN JUNE',800,110,T-d,76,bg=YE)
    else:u=T-b;field16(c,u,1.,.25);[corn(c,60+(i%12)*160+40*(i//12),800+110*(i//12),.7,.8) for i in range(24)];cal(c,360,520,1.1,'JUNE','cold',back((u-.1)/.3));cal(c,720,520,1.1,'JULY','cold',back((u-.5)/.3));cal(c,1080,520,1.1,'AUGUST','cold',back((u-.9)/.3));label(c,'THE COLD KEEPS COMING BACK',800,110,u,66)
@shot(v(44)-.2)
def hunger(c,t,T):
    b=wd(44,'food prices')-.1;B=b-T+t
    if T<b:m=Mp(-32,46,15.5,960,600);atl2(c,m,t);[c.drawCircle(*m(*q),(70+13*sin(t*3.4+i))*sm((t-.5-.2*i)/.5),pt('E0453A',.32)) for i,q in enumerate(((-73,43),(-68,46),(8,48),(-7,53),(2,47)))];label(c,'NORTH AMERICA',*[int(q) for q in m(-72,37)],t-.6,46);label(c,'EUROPE',*[int(q) for q in m(8,42)],t-1.2,46);label(c,'CROPS FAIL ON TWO SIDES OF THE OCEAN',800,110,t-.2,56)
    else:
        u=T-b;room(c,t,'8A7A64','948470','5A4638',850,170);[shelf(c,1120,360+i*200,620,lambda c,x,y,j,i=i:(i+j)%3==0 and c.drawPath(ell(x,y-24,52,26),pt('C98A4E')),5) for i in(0,1)];pp(c,'sk',u,1560,1000,1.42,TEL[1],-1,shade=False,sad=.4,arm=((60,-50),(.8,.4,(90,-90))));desk_(c,1180,1800,850,b=1100);pp(c,'by',u,760,1010,1.42,W1,1,sad=(0.,(.6,.4,.9)),arm=((60,-50),(1.,.4,(50,-40))));q=back((u-.2)/.35);q>0 and (G(c,1060,520,q),rr(c,-150,-120,300,250,14,pt('FFF8E6')),text(c,'BREAD',0,-40,66,NV),arrow(c,(-70,100),(70,0),RD,min(1,u/.7),18),c.restore());label(c,'FOOD COSTS MORE',800,110,u,76,bg=YE)
@shot(v(45)-.2)
def tambora(c,t,T):
    b=wd(45,'Mount')-.1;m=Mp(118,-4,38.,960,600);c.drawPaint(pt('3E8FB8'));[c.drawPath(poly(spline([(x,y),(x+50,y-12),(x+100,y)],8),False),ln('7FC3DE',5,.5)) for x in range(-60,2000,220) for y in range(60+(x//220%2)*60,1100,130)]
    ISL=[[(95.3,5.6),(98,4),(100.4,2.2),(103.4,-.8),(106,-3),(105.8,-5.8),(104,-5.6),(101,-2.6),(98.6,1.6)],[(105.2,-6.8),(107,-6),(110.8,-6.4),(112.8,-7),(114.4,-7.8),(114.4,-8.6),(110,-8.1),(106.4,-7.4)],[(109,1.4),(111.4,2.4),(114,4.6),(117,7),(119,5),(117.8,1),(116.4,-3.6),(114.4,-4),(110.2,-2.8)],[(119.4,-5.6),(119.8,-.6),(121,1.2),(124.8,1.5),(121,.4),(120.6,-1),(123.2,-.8),(121.6,-2),(123,-4.6),(121.4,-4.6),(120.4,-2.8),(120.4,-5.5)],[(116.7,-9),(117.6,-8.4),(119.1,-8.3),(118.9,-8.8),(117.4,-9.1)],[(119.8,-8.5),(122.8,-8.2),(122.6,-8.8),(120,-8.9)],[(131,-.8),(134.2,-.8),(138,-1.7),(141,-2.6),(141,-9),(138,-8.4),(134,-4),(132.6,-3.4)],[(124,-9.4),(127,-8.4),(125,-10),(123.6,-10.2)]]
    [m.land(c,q,'E9D6A4',5) for q in ISL];x,y=m(118.0,-8.25);label(c,'INDONESIA',800,560-250,t-.4,50) if 0 else None
    if T>b:u=T-b;c.drawPath(poly([(x-60,y+10),(x-16,y-60),(x+16,y-60),(x+60,y+10)]),pt('7A4A3A'));steam(c,x,y-50,u+3,12,220,380,.8*sm(u/.6),1.,4,60,'6A6472');c.drawCircle(x,y-58,14,pt('FF8A2E'));label(c,'MOUNT TAMBORA',int(x),int(y+76),u,56,bg=YE)
    label(c,'ONE YEAR EARLIER · 1815',800,110,t-.2,72)
@shot(v(46)-.2)
def haze(c,t,T):
    b=wd(46,'reduced')-.1;d=wd(46,'contributed')-.1;k=sm((T-b)/1.4);c.drawPaint(pt(mixc('2B3E86','3A4470',k)));stars(c,t,50);R=1500;c.drawCircle(960,2230,R+260,pt('5C7AB8',.25));c.drawCircle(960,2230,R+120,pt('8FB4DC',.3));c.drawCircle(960,2230,R,pt('4F96C8'));c.save();c.clipPath(ell(960,2230,R),skia.ClipOp.kIntersect,True);[c.drawPath(ell(x,y,w,h),pt('7FB46A')) for x,y,w,h in((420,900,260,70),(1240,860,330,60),(860,1010,200,50))];c.restore()
    c.drawCircle(300,250,110,pt('FFD23F'));glow(c,300,250,280,'FFD23F',.4);[arrow(c,(430+i*40,300-i*20+20),(760+i*240,560+(-20,10,-10)[i]),YE,1,16) for i in range(3)];[arrow(c,(790+i*240,640),(810+i*250,760),YE,1,(16,16,16)[i]*(1-.6*k)) for i in range(3)]
    e=sm((t-.2)/1.4);P9=[(960+(i-13)*78*e,612+abs((i-13)*e)**2*1.3+7*sin(t+i)) for i in range(27)];[c.drawPath(poly(spline(P9,90),False),ln('B9A694',z,.4*sm(t/.5))) for z in(62,34)] if e>.02 else None;label(c,'A HAZE HIGH IN THE AIR',1580,440,t-1.,52);label(c,'VOLCANIC MATERIAL SPREADS',800,110,t-.2 if T<b else -1,64);label(c,'LESS SUNLIGHT GETS THROUGH',800,110,T-b if T<d else -1,66);label(c,'IT HELPED COOL THE GROUND',800,110,T-d,66,bg=YE);label(c,'SCHEMATIC · NOT TO SCALE',1640,1010,9,38)
@shot(v(47)-.2)
def varied(c,t,T):
    b=v(48)-.1;d=wd(48,'known as')-.1
    if T<b:
        dots(c,'5E7A8A','688696',t)
        for i,(s,q,fn) in enumerate((('SOME PLACES: MUCH COLDER',500,lambda c:(frost(c,.6),therm(c,0,0,1,.2,'4FA3E0')) if 0 else (rect(c,-300,-220,600,440,'DCE9F2'),[corn(c,-200+i*100,160,1.3,.9) for i in range(5)])),('OTHERS: LESS SO',1330,lambda c:(rect(c,-300,-220,600,440,'BFE0EE'),rect(c,-300,130,600,90,'8DAA6A'),[corn(c,-200+i*100,160,1.3,.15) for i in range(5)])))):k=back((t+.12-.25*i)/.35);k>0 and (G(c,q,580,k),rr(c,-316,-236,640,480,20,pt('FFFFFF')),c.save(),c.clipRect(skia.Rect.MakeXYWH(-300,-220,608,448)),fn(c),c.restore(),c.restore(),label(c,s,q,880,t-.3-.4*i,50))
        label(c,'NOT THE SAME EVERYWHERE',800,110,t-.1,66)
    else:
        u=T-b;field16(c,u,.8,0.);[corn(c,60+(i%12)*160+40*(i//12),800+110*(i//12),.75,.9) for i in range(24) if not 600<60+(i%12)*160+40*(i//12)<1160];pp(c,'fe',u,760,1000,1.4,FRM,1,sad=.8,head=.12,hold=None,arm=((60,-40),(1.,.5,(90,-40))));pp(c,'ff',u,1075,1000,1.36,W3,-1,sad=.8,arm=((50,-50),(1.4,.5,(80,-90))));label(c,'BRINGING IN A POOR HARVEST',800,110,u-.1 if T<d else -1,62);label(c,'“THE YEAR WITHOUT A SUMMER”',800,110,T-d,66,bg=YE)
# ================================================================ 5 skylab
card(ve(48)+.95,5)
def space(c,t,lon=110,lat=-24,y=1560,R=960):c.drawPaint(pt('101A44'));stars(c,t,130);globe(c,960,y,R,lon,lat)
@shot(v(49)-.2)
def back79(c,t,T):
    b=v(50)-.1;d=v(51)-.1;space(c,t,60+t*1.2,-20);u=t/9.
    if T<b:skylab(c,700+330*u,420+90*u,1.25,-12+4*sin(t*.6));label(c,'JULY 11, 1979',800,110,t-.2 if T<wd(49,'space station') else -1,76);label(c,'SKYLAB COMES DOWN',800,110,T-wd(49,'space station'),76,bg=YE)
    else:skylab(c,760+20*(T-b),440,1.25,-8);label(c,'THE PLAN: STAY UP FOR YEARS',800,110,T-b,66)
    label(c,'SCHEMATIC · NOT TO SCALE',1640,1010,9,38)
@shot(v(51)-.2)
def drag(c,t,T):
    b=wd(51,'and the planned')-.1;B=b-T+t
    if T<b:
        c.drawPaint(pt('101A44'));stars(c,t,90);sunb(c,190,300,150,t);k=sm((t-1.)/2.);c.drawCircle(1200,700,250+70+60*k,pt('6BC0E0',.22));c.drawCircle(1200,700,250+34+30*k,pt('8FD6EE',.3));globe(c,1200,700,250,60,-10);r=lerp(410,352,k);a=t*.55-1.9;c.drawCircle(1200,700,410,ln_('FFFFFF',5,(16,16),.5));skylab(c,1200+r*cos(a),700+r*sin(a),.3,math.degrees(a)+90);[arrow(c,(360,300+i*70),(640+i*20,420+i*70),YE,sm((t-.4)/.6),14) for i in range(3)];label(c,'THE SUN GETS MORE ACTIVE',800,110,t-.2 if t<3.2 else -1,64);label(c,'THIN AIR SWELLS AND SLOWS SKYLAB',800,110,t-3.3 if t>3.3 else -1,58,bg=YE);label(c,'SCHEMATIC · NOT TO SCALE',1640,1010,9,38)
    else:
        u=T-b;space(c,t,70,-20);skylab(c,1200,430+16*u,1.,-10);x=430;y=560;shuttle(c,x,y,1.);s_=sm((u-.6)/.6);s_>0 and c.drawPath(poly(spline([(640,520),(800,470),(960,440)],20),False),ln_('FFFFFF',8,(22,18),s_));cross_(c,800,470,46,(T-wd(51,'did not arrive'))/.4) if T>wd(51,'did not arrive') else None;label(c,'THE PLAN: A SHUTTLE PUSHES IT UP',800,110,u if T<wd(51,'did not arrive') else -1,58);label(c,'IT CAME TOO LATE',800,110,T-wd(51,'did not arrive'),76,bg=YE);label(c,'SCHEMATIC · NOT TO SCALE',1640,1010,9,38)
def shuttle(c,x,y,s):
    G(c,x,y,s,-8);c.drawPath(poly([(-190,-34),(-150,-130),(-110,-130),(-80,-34)]),pt('E3E8EE'));fill(c,smooth([(-190,-40),(90,-44),(180,-10),(196,14),(150,34),(-190,36)],50),'F4F6F8',9,.2);c.drawPath(poly([(-180,36),(60,30),(-120,86),(-190,80)]),pt('2A3050'));rr(c,96,-30,40,18,5,pt('2A3050'));rect(c,-150,-40,200,10,'C9CDD8');c.restore()
def control(c,t):
    c.drawPaint(pt('2E3A52'));rr(c,330,190,1000,440,14,pt('17203A'));c.save();c.clipRect(skia.Rect.MakeXYWH(346,206,968,408));m=Mp(100,-10,7.4,830,420);[m.land(c,spline(L,120,True),'3E6A5A',0) for L in s1.LAND];c.drawPath(poly([(346+q*12,410+110*sin((q*12)/968*2*pi)) for q in range(82)],False),ln('FFCD40',7));u=(t*.05)%1;skylab(c,346+968*u,410+110*sin(u*2*pi),.18,0);c.restore();rect(c,-20,900,1960,300,'232C42')
def console(c,x,g,s):G(c,x,g,s);fill(c,poly([(-190,-190),(190,-190),(220,0),(-220,0)]),'6A7490',10,.2);rect(c,-204,-206,408,22,'8E99B4');[c.drawCircle(-130+i*52,-120,12,pt(('E0453A','FFCD40','4BE0A0')[i%3])) for i in range(6)];c.restore()
@shot(v(52)-.2)
def command(c,t,T):
    b=wd(52,'sending it')-.1;B=b-T+t
    if T<b:control(c,t);[pp(c,'ct%d'%i,t,360+i*560,1062,1.36,q,(1,1,-1)[i],shade=False,focus=.9,arm=((60,-50),(1.4+.3*i,.3,(90,-40)),(2.+.3*i,.3,(70,-60)))) for i,q in enumerate(CTL)];[console(c,(470,980,1430)[i],1072,1.) for i in range(3)];label(c,'ONE LAST COMMAND',800,110,t-.2,74)
    else:u=T-b;space(c,t,75,-22);skylab(c,860+10*u,460+8*u,1.3,-10+26*u);label(c,'A SLOW TUMBLE',800,110,u,78,bg=YE);label(c,'SCHEMATIC · NOT TO SCALE',1640,1010,9,38)
@shot(v(53)-.2)
def aim(c,t,T):
    b=v(54)-.1;m=Mp(105,-24,20.,960,590);c.drawPaint(pt('3E8FB8'));wv(c,t);[m.land(c,spline(L,150,True),'E9D6A4',6) for L in s1.LAND[:1]+s1.LAND[3:4]];m.land(c,AU_,'E9D6A4',6);x,y=m(88,-30);k=sm(t/.6);z=1+.045*sin(t*3.2);k=k*z;c.drawPath(ell(x,y,210*k,130*k),pt('FFCD40',.35));c.drawPath(ell(x,y,210*k+.1,130*k+.1),ln_('FFFFFF',8,(22,16),k));label(c,'THE HOPE: HERE',int(x),int(y+10),t-.5,54,bg=YE);label(c,'AUSTRALIA',*[int(q) for q in m(134,-25)],t-.3,50);label(c,'INDIAN OCEAN',800,110,t-.2 if T<b else -1,72);label(c,'NOBODY AIMED IT AT AUSTRALIA',800,110,T-b,62)
AU_=[(114.0,-22.0),(113.4,-24.5),(114.2,-27.2),(115.7,-32.2),(115.0,-34.2),(118.0,-35.0),(121.9,-33.9),(124.0,-33.0),(131.2,-31.5),(135.6,-34.8),(137.6,-33),(139.5,-36.5),(143.5,-38.8),(146.3,-39),(150,-37.4),(152.5,-32.3),(153.3,-26),(149.5,-21.5),(145.4,-15),(142.5,-10.8),(140.9,-17.6),(135.7,-15),(137,-12.3),(131,-12),(126.8,-13.9),(122.2,-18.2)]
@shot(v(55)-.2)
def burn(c,t,T):
    b=v(56)-.1;d=wd(56,'but some')-.1
    if T<b:
        sky(c,[(0,'0B1230'),(500,'1E2E66'),(820,'3E5A9A')]);stars(c,t,70);u=min(1,t/3.2)
        for i in range(9):x=300+i*20+u*(900-i*50);y=240+u*(330+i*18);L=260-14*i;c.drawPath(tube([(x-L,y-L*.36),(x-L*.4,y-L*.144),(x,y)],[1,9-.6*i,13-i],16),pt(('FF8A2E','FFB52E','FFE08A')[i%3],.85*sm(t/.5)));c.drawCircle(x,y,10-.7*i,pt('FFF3C8',sm(t/.5)))
        wavy(c,900,'0E1638',26,.004,.3);label(c,'MUCH OF IT BURNS UP',800,110,t-.2,72)
    else:
        m=Mp(112,-31,40.,960,560);c.drawPaint(pt('3E8FB8'));wv(c,t);m.land(c,WA_,'F2B84B',6);m.land(c,AU2,'E9D6A4',6);u=T-b;g=np.random.default_rng(6);k=sm(u/1.2);p0,p1=m(92,-42.),m(126,-30.5);c.drawPath(tube([p0,((p0[0]+p1[0])/2,(p0[1]+p1[1])/2-10),p1],[64,60,50],24),pt('FFFFFF',.25*k))
        for i in range(34):
            q=i/33;x=lerp(p0[0],p1[0],q)+g.uniform(-20,20);y=lerp(p0[1],p1[1],q)+g.uniform(-44,44);e=(u-.3-.05*i) if q<.72 else T-d-.05*(i-24);h=back(e/.3);h>0 and c.drawCircle(x,y,(9+2.6*sin(t*4+i))*h,pt('E0453A' if q>=.72 else 'FFF3C8'))
        label(c,'WESTERN AUSTRALIA',*[int(q) for q in m(121.5,-25)],u-.5,48);city(c,m,121.9,-33.86,'ESPERANCE',T-d-.6,40,66,48);label(c,'MOST PIECES FALL IN THE OCEAN',800,110,u if T<d else -1,62);label(c,'BUT SOME LAND HERE',800,110,T-d,72,bg=YE);label(c,'SIMPLIFIED MAP',1700,1010,u-.5,38)
from b1 import WA as WA_,AU as AU2
@shot(v(57)-.2)
def years(c,t,T):
    b=wd(57,'six years')-.1;c.drawPaint(pt('1E2A5E'));stars(c,t,60);y=600;k=sm((t-.3)/1.8);c.drawLine(280,y,280+1360*k,y,ln('FFFFFF',14));[(c.drawCircle(280+i*226.7,y,(26 if i in(0,6) else 14)*back((k*6-i+.3)/.3),pt(YE if i in(0,6) else 'FFFFFF')),k*6>i-.2 and text(c,str(1973+i),280+i*226.7,y+90,56 if i in(0,6) else 40,'FFFFFF')) for i in range(7)];skylab(c,lerp(330,1580,k),lerp(400,440,k),.8,lerp(-10,40,k));label(c,'LAUNCHED: MAY 1973',800,110,t-.2 if T<b else -1,72);label(c,'DOWN AGAIN: SIX YEARS LATER',800,110,T-b,66,bg=YE)
def cheque(c,x,y,k):
    if k<=0:return
    G(c,x,y,k,-2);rr(c,-210,-104,440,220,10,pt(NV,.2));rr(c,-220,-112,440,220,10,pt('D6E6EE'));text(c,'CHEQUE',-196,-58,44,'46507A',al='l');text(c,'To: Esperance',-196,6,50,NV,al='l');text(c,'For: the fine',-196,66,44,'46507A',al='l');rr(c,56,-92,146,64,6,pt('FFFFFF'));text(c,'A$400',129,-44,48,'3A5A3E');c.restore()
def esper(c,t):sky(c,[(0,'6FC0E8'),(420,'DDF1F4')]);clouds(c,t,9,120,n=3);rect(c,-20,560,1960,100,'3FA0C4');wavy(c,620,'E9D3A0',10,.004,.6);rect(c,-20,700,1960,460,'D9BC8A')
def piece(c,x,y,s,r=0.):G(c,x,y,s,r);fill(c,poly([(-90,-10),(-60,-64),(10,-54),(60,-78),(96,-22),(70,8),(-60,14)]),'8E99A8',9,.26);c.drawLine(-50,-30,60,-40,ln('5A6472',6));c.drawPath(ell(20,-22,18,14),pt('3A4250'));c.restore()
@shot(v(58)-.2)
def fine(c,t,T):
    b=wd(58,'four-hundred')-.1 if 'four-hundred' in J[58]['text'] else v(58)+3.8;esper(c,t);piece(c,1010,1010,1.);piece(c,1230,1030,.6,14);pp(c,'es',t,-160,1010,1.36,ESP,1,w=(0,625,.1,2.8),curious=(.5,(b-T+t,.4,0.)),focus=(0.,(b-T+t,.4,.6)),hold=inhand('letter') if T>b-.4 else None,arm=((50,-40),(b-T+t-.5,.4,(88,-90))))
    k=back((T-b)/.35);k>0 and pcard(c,1440,540,.98,T-b,[('To: NASA',62),None,('For: littering',62),None,('A$400',150,'A8432E')],k,2,head='FINE');k>0 and label(c,'OUR OWN DRAWING',1440,910,T-b-.4,38);label(c,'ESPERANCE, AUSTRALIA',800,110,t-.2 if T<b else -1,68);label(c,'A LOCAL LITTERING FINE',800,110,T-b,68,bg=YE)
@shot(v(59)-.2)
def radio_(c,t,T):
    b=wd(59,'and a cheque')-.1 if 'and a cheque' in J[59]['text'] else v(59)+4.3;d=wd(59,'thirty years')-.1
    if T<b:
        room(c,t,'4A3E6E','544878','3A2E4A',850,140);rr(c,1180,240,420,150,18,pt('E0453A' if t%2<1.99 else 'E0453A'));text(c,'ON AIR',1390,345,104,'FFFFFF');pp(c,'dj',t,560,1010,1.5,DJ,1,shade=False,joy=(.6,(1.,.4,.9)),arm=((80,-70),(.8,.4,(100,-140)),(2.,.4,(80,-70)),(3.,.4,(104,-130))));desk_(c,700,1720,850,'6A5488',1100);c.drawPath(tube([(900,842),(860,760),(790,700)],[7,7,7],14),pt('8E99A8'));c.drawPath(ell(770,684,30,42),pt('23283A'));[bill(c,1080+i*120,800-16*(i%2),.6*back((t-1.4-.35*i)/.35),(-6,4,-3,5)[i]) for i in range(4)];label(c,'A RADIO SHOW RAISES THE MONEY',800,110,t-.2,62)
    elif T>=d:
        c.save();cam_(c,1.45,900,715);esper(c,t);pp(c,'e3',t,760,1010,1.36,ESP,1,joy=1.,arm=((74,-74),(d-T+t+.5,.4,(80,-96)),(d-T+t+1.6,.4,(74,-74))),hold=lambda c,h1,h2:cheque(c,float(h1[0])+34,float(h1[1])-14,.21));c.restore();label(c,'30 YEARS LATER',800,110,T-d,84,bg=YE);cheque(c,1440,560,1.15);label(c,'ENLARGED · OUR OWN DRAWING',1440,735,9,38)
    else:
        u=T-b;esper(c,t);pp(c,'e2',u,560,1010,1.36,ESP,1,joy=(0.,(.6,.4,1.)),arm=((50,-40),(.5,.4,(100,-64))));pp(c,'d2',u,1280,1010,1.36,DJ,-1,joy=.8,arm=(62,-60));cheque(c,1124,694,.21);k_=back((u-.5)/.35);cheque(c,850,350,.95*k_);label(c,'ENLARGED · OUR OWN DRAWING',850,494,u-.8,38);label(c,'2009: THE CHEQUE ARRIVES',800,110,u if T<d else -1,70,bg=YE)
# ================================================================ 4 mona lisa
card(ve(59)+.95,4)
from b1 import mus
@shot(v(60)-.2)
def taken(c,t,T):
    b=wd(60,'was taken')-.1;u=1 if T>=b else 0;c.save();u and cam_(c,1.3,770,560);mus(c,t);ghost(c,920,470,1.5,1.) if u else portrait(c,920,470,1.5);u and pp(c,'gd',t,1330,1040,1.5,POL,-1,awe=1.,arm=((60,-110),(b-T+t+1.2,.4,(80,-150)),(b-T+t+3.,.4,(60,-110))));c.restore();label(c,'PARIS · AUGUST 21, 1911',800,110,t-.2 if T<b else -1,68);label(c,'THE MONA LISA IS GONE',800,110,T-b,74,bg=YE);label(c,'THE PAINTING: OUR OWN SIMPLE SKETCH',800,1010,t-.6 if u<=0 else -1,40)
@shot(v(61)-.2)
def peru(c,t,T):
    b=wd(61,'took the')-.1;d=v(62)-.1;room(c,t,'6E6A5E','78746A','4A3E36',850,170);window_(c,170,240,260,310,lambda c:rect(c,150,220,300,350,'9CB4CC'));table(c,960,1560,800,1010);[c.drawRect(skia.Rect.MakeXYWH(1020+i*26,560+i*10,300,226-i*10),ln('BFE0EE',9)) for i in range(2)] if T<b else (portrait(c,1260,686,.9) if T<d else None);pp(c,'pg',t,700,1010,1.5,PER,1,focus=.5,arm=((60,-50),(.8,.4,(112,-60)),(2.2,.4,(90,-90)),(b-T+t+.3,.4,(112,-80))))
    label(c,'VINCENZO PERUGGIA, GLAZIER',800,110,t-.2 if T<b else -1,64);label(c,'HE TOOK THE PAINTING',800,110,T-b if T<d else -1,72,bg=YE);u=T-d
    if u>0:[cal(c,1060+i*262,560,.9,s,'',back((u-.1-.3*i)/.3)) for i,s in enumerate(('1911','1912','1913'))];label(c,'MORE THAN TWO YEARS',800,110,u,74)
EU=[(-1.8,43.4),(-1.2,46),(-4.6,47.9),(-4.7,48.5),(-1.6,48.7),(-1.8,49.7),(.2,49.6),(1.6,50.8),(4.2,51.9),(5,53.2),(8.6,53.8),(9,57),(10.6,57.6),(10.9,54.2),(14.2,54),(19,54.4),(24,57),(30,57),(30,44),(27.6,42.4),(26,40.8),(23,40.4),(24,38),(22.4,36.6),(19.4,41.8),(16.4,43.4),(13.6,45.1),(12.4,45.3),(12.4,44.2),(13.6,43.5),(14.4,42.4),(16.2,41.8),(18.4,40.1),(16.9,40.4),(16.4,39),(15.8,38),(15.8,40),(13.6,41.2),(11.2,42.4),(10.2,43.9),(8.8,44.4),(7.5,43.8),(6.2,43.1),(4,43.5),(3.1,42.4),(0,42.2)]
def eumap(c,m):c.drawPaint(pt('3E8FB8'));m.land(c,[(-1.8,43.4),(3.1,42.4),(0,38.6),(-9,37),(-9,43.2)],'D8D3BE',4);m.land(c,EU,'E9D6A4',8);m.land(c,UK,'D8D3BE',4);m.land(c,[(8.6,41.3),(9.5,43),(9.5,41.4)],'E9D6A4',3);m.land(c,[(8.2,41),(9.7,41),(9.6,39.2),(8.4,39)],'E9D6A4',3)
@shot(v(63)-.2)
def florence(c,t,T):
    b=wd(63,'an art dealer')-.1;d=v(64)-.1;m=Mp(6.6,45.8,54.,930,600)
    if T<b:eumap(c,m);k=(t-.3)/1.6;p=dashp(c,[m(2.35,48.86),m(5,47),m(8.6,45.6),m(11.25,43.77)],k);city(c,m,2.35,48.86,'PARIS',t-.1,-90,-50);city(c,m,11.25,43.77,'FLORENCE',t-1.5,150,60,54,YE);label(c,'FROM PARIS TO FLORENCE',800,110,t-.2,68)
    else:
        u=T-b;D=d-b;room(c,t,'7A5A4A','846454','4A3A34',850,170);[(rr(c,x-90,280,180,220,4,pt('C9973E')),rect(c,x-74,296,148,188,k)) for x,k in((260,'6E8A9A'),(1560,'8A7A5E'))];pp(c,'pf',u,620,1010,1.46,PER,1,smile=.4,arm=((60,-50),(.5,.4,(92,-110)),(1.8,.4,(60,-60)),(2.6,.4,(90,-100))));pp(c,'ge',u,1180,1010,1.46,GER,-1,curious=(0.,(.8,.4,1.),(D,.4,0.)),focus=(0.,(D,.4,1.)),arm=((50,-50),(1.,.4,(70,-150)),(D+.3,.5,(60,-60))));label(c,'ART DEALER ALFREDO GERI',800,110,u if T<d else -1,66);label(c,'HE WARNS THE AUTHORITIES',800,110,T-d,66,bg=YE);T>d and pp(c,'po',T-d,2060,1016,1.46,POL,-1,w=(0,340,.4,2.),focus=.8)
@shot(v(65)-.2)
def recov(c,t,T):
    room(c,t,'5E6A7A','687484','4A3A34',850,170);table(c,640,1280,800,1010);portrait(c,960,672,1.05,1,0.);pp(c,'p65',t,440,1010,1.46,POL,1,joy=(0.,(.6,.4,.8)),arm=((60,-50),(.5,.4,(116,-90))));pp(c,'g65',t,1480,1010,1.46,GER,-1,relief=(0.,(.8,.5,.8)),arm=((50,-50),(1.,.4,(100,-80))));label(c,'FOUND · DECEMBER 1913',800,110,t-.2,74,bg=YE)
@shot(v(66)-.2)
def home(c,t,T):
    b=wd(66,'it returned')-.1;m=Mp(6.6,45.8,54.,930,600)
    if T<b:eumap(c,m);[city(c,m,lo,la,s,t-.2-.4*i,dx,dy,50) for i,(lo,la,s,dx,dy) in enumerate(((11.25,43.77,'FLORENCE',150,10),(12.5,41.9,'ROME',130,10),(9.19,45.46,'MILAN',100,-44)))];label(c,'FIRST SHOWN IN ITALY',800,110,t-.2,72)
    else:u=T-b;mus(c,t);portrait(c,920,470,1.5);[pp(c,'vi%d'%i,u,x,1040+i*4,1.5,q,f,joy=(.2,(.6+.2*i,.4,.9)),head=(0.,(2.6+.5*i,.4,-.1),(4.2+.4*i,.4,.06)),arm=((40,-20),(1.+.3*i,.4,(80,-120)),(2.6+.4*i,.4,(56,-60)),(3.7+.4*i,.4,(92,-130)),(5.2+.3*i,.5,(50,-40)))) for i,(x,q,f) in enumerate(((420,PER_V,1),(1420,PER_W,-1)))];label(c,'BACK HOME · JANUARY 4, 1914',800,110,u,68,bg=YE)
PER_V=cl('4A6A5E','2E3344','3A2A22','E9B592');PER_W=cl('B06A7A','3A3448','6B4A34','F0BFA0',skirt='7A4456')
