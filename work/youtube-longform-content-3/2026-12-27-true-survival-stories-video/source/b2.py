from w import *
def walkers(c,L,t,s=1.6,sp=7,k=OR):[dot_man(c,x,y,s,k,t,0,step=t*sp+i*1.7) for i,(x,y) in enumerate(L)]
def pole(c,x,y,L=150):c.drawLine(x,y,x+6,y-L,ln('5B4334',7))
# ================================================================ 7 Joshua Tree
card(ve(31)+.45,7)
RO=dict(HK,jac='4C8C9A',jac2='3A7482',tro='6B5A46',hair='8A8F98',skin='F0BFA0',hat='F4EEDC',band='7A5C44')
@shot(v(32)-.2)
def jday(c,t,T):
    josh(c,t,70*t);man_(c,'j1',t,420,1010,1.35,RO,w=(0,460,0,8.),hatless=False,pose=P(bl=(1.4,4.)));label(c,'EDWARD ROSENTHAL',760,120,t-.4 if T<wd(32,'after') else -1,72);label(c,'THE PLAN: A DAY HIKE',760,120,T-wd(32,'after'),72,bg=YE)
@shot(v(33)-.2)
def ravines(c,t,T):
    josh(c,t,300);[(c.drawPath(poly([(x-w,1200),(x-w*.7,y+140),(x-w*.2,y),(x+w*.3,y+40),(x+w*.8,y+170),(x+w,1200)]),pt(k)),c.drawPath(poly([(x-w*.2,y),(x+w*.3,y+40),(x+w*.8,y+170),(x+w,1200),(x+w*.1,1200)]),pt(dk(k,.2)))) for x,w,y,k in((300,520,610,'D9A878'),(1580,560,560,'D0986A'),(940,420,740,'E4BC8C'))]
    q=t*16;walkers(c,[(170+q+75*i,625+165-1.05*(170+q+75*i)*.42+70) for i in range(3)],t,1.35);walkers(c,[(1360+q*.8+80*i,640-.12*(q+80*i)) for i in range(2)],t,1.35);walkers(c,[(820+q+80*i,800-22*i-q*.2) for i in range(2)],t,1.35)
    label(c,'STEEP HILLS',420,440,T-wd(33,'steep')+.1,62);label(c,'RAVINES',1210,880,T-wd(33,'ravines')+.1,62);label(c,'SEARCH TEAMS IN ROUGH COUNTRY',780,120,t-.4,68,bg=YE)
@shot(v(34)-.2)
def tracks(c,t,T):
    c.drawPaint(pt('E8C99C'));[c.drawPath(ell((i*379)%1960,(i*227)%1090,26+(i*13)%44,7+(i*5)%9),pt(('DDB888','F1D8B0')[i%2])) for i in range(70)];[c.drawCircle((i*523)%1940,(i*311)%1080,4+i%5,pt('B99468')) for i in range(46)]
    def prints(k=1.):
        for i in range(7):
            x,y=180+260*i,(640 if i%2 else 500);a=sm((t-.15*i)/.3);c.save();c.translate(x,y);c.rotate(84);c.drawPath(smooth([(-26,24),(-42,-20),(-40,-70),(-10,-104),(26,-92),(42,-50),(34,0),(22,26)],50),pt('BC8E5A',a));c.drawPath(smooth([(-26,48),(22,48),(28,86),(0,106),(-30,88)],40),pt('BC8E5A',a));[c.drawLine(-22,q+6,24,q-4,ln('9C7040',8,a)) for q in(-70,-44,-18)];c.drawLine(-16,76,14,76,ln('9C7040',8,a));c.restore()
    prints();x=lerp(300,1130,sm((t-.6)/2.2));lens(c,x,570,190,lambda c:(c.translate(x,570),c.scale(1.35,1.35),c.translate(-x,-570),c.drawPaint(pt('F0D3A6')),prints()),1.,NV,True);label(c,'TRACKS, BELIEVED TO BE HIS',800,140,T-wd(34,'found'),72,bg=YE)
@shot(v(35)-.2)
def ravine(c,t,T):
    b=wd(35,'a county')-.2;josh(c,t,420,.15);c.drawPath(poly([(-20,1200),(-20,520),(360,560),(560,900),(700,985),(1200,985),(1360,880),(1560,500),(1960,460),(1960,1200)]),pt('D9A070'));c.drawPath(poly([(1200,985),(1360,880),(1560,500),(1960,460),(1960,1200),(1200,1200)]),pt('B97A56'));c.drawPath(poly([(840,985),(1200,985),(1360,880),(1500,610),(1180,800)]),pt('7A4E4A',.6))
    man_(c,'r7',t,1040,1010,1.0,RO,hatless=False,f=-1,pose=P(crouch=(.85,(b-T+t+1.6,.7,0.)),arm=((44,-10),(b-T+t+2.,.4,(56,-165))),bl=(1.2,3.6,6.)));x=lerp(-420,640,sm((T-b)/2.4));heli(c,x,300,1.15,t,band_='3E78B8',tilt=7*(1-sm((T-b-1.6)/.8)))
    T>b+2.4 and pulse(c,1040,880,170,190,T-b-2.4);label(c,'NEARLY SIX DAYS LATER',800,120,t-.3 if T<b+.3 else -1,74);label(c,'SPOTTED IN THE SHADE, THURSDAY MORNING',790,110,T-wd(35,'alive')+.2,62,bg=YE)
@shot(v(36)-.2)
def aid(c,t,T):
    josh(c,t,420);b=wd(36,'and was')-.1
    if T<b+.35:man_(c,'q1',t,820,1000,1.35,RO,hatless=False,pose=P(crouch=.8,bl=(1.,2.4),gaze=(1,0)));man_(c,'q2',t,1130,1000,1.35,SR_[1],f=-1,pose=P(crouch=.55,arm=((60,-30),(.6,.4,(84,-60))),bl=(1.6,)));rr(c,1240,900,150,100,16,pt('E0453A'));rect(c,1300,920,30,60,'FFFFFF');rect(c,1285,935,60,30,'FFFFFF');label(c,'FIRST AID',800,130,t-.3,80,bg=YE)
    k=sm((T-b)/.35)
    if k>0:
        c.save();c.translate(0,1100*(1-k));rect(c,-20,-20,1960,1140,'BFE3E6');rect(c,-20,900,1960,300,'8A8FA0');rr(c,980,300,760,620,14,pt('FFFFFF'));[rr(c,1040+i%4*165,370+i//4*150,100,90,8,pt('8CC7E8')) for i in range(8)];rr(c,1270,730,180,190,8,pt('5E7FA8'));rr(c,1290,190,140,140,20,pt('E0453A'));rect(c,1346,212,28,96,'FFFFFF');rect(c,1312,246,96,28,'FFFFFF')
        x=lerp(-300,520,sm((T-b)/1.8));rr(c,x-230,700,460,200,28,pt('FFFFFF'));rect(c,x-230,800,460,30,'E0453A');rr(c,x+90,724,110,70,12,pt('8CC7E8'));rr(c,x-40,676,70,26,10,pt('3E8FC9'));[(c.drawCircle(x+q,904,44,pt(NV)),c.drawCircle(x+q,904,18,pt('C9D2DA'))) for q in(-130,130)];label(c,'TO A MEDICAL CENTER',780,130,T-b-.1,74,bg=YE);c.restore()
@shot(v(37)-.2)
def together(c,t,T):
    b=v(38)-.1;dots(c,'2F6B57','387762',t);topo(c,960,720,900,420,back(t/.4),11,'F6EBCF','D2BC8E',lambda:[pin(c,x,y,(T-wd(38,'many')-.3*i)/.3,h,.9) for i,(x,y,h) in enumerate(((-250,40,OR),(-60,-60,'3E8FC9'),(120,80,'4C9A66'),(290,-30,'8B5FC4')))],None)
    for i,(x,f,q) in enumerate(((230,1,SR_[0]),(560,1,VIS[1]),(1380,-1,SR_[1]),(1690,-1,dict(VIS[2],short=1)))):man_(c,'tg%d'%i,t,x,1010,1.3,q,f=f,pose=P(gaze=(1,.5),head=.1,bl=(1.+.7*i,4.+.5*i,8.),arm=((40,-20),(1.2+1.9*i,.5,(84,-50)),(3.+1.9*i,.5,(40,-20)))))
    label(c,'SEVERAL ORGANIZATIONS',800,130,t-.4 if T<b else -1,74,bg=YE);label(c,'ONE AIRCRAFT SEES HIM…',800,130,T-b if T<wd(38,'the work') else -1,70);label(c,'…MANY PEOPLE COMPARE WHAT THEY KNOW',800,130,T-wd(38,'the work'),62,bg=YE)
@shot(v(39)-.2)
def airground(c,t,T):
    josh(c,t,200+40*t);heli(c,lerp(300,1000,sm(t/4)),330,1.1,t,band_='3E78B8');walkers(c,[(420+60*t+190*i,1000-14*(i%2)) for i in range(5)],t,2.);label(c,'ON THE GROUND',820,730,t-.7,68,bg=YE);label(c,'AND IN THE AIR',700,140,T-wd(39,'as well'),68,bg=YE)
# ================================================================ 6 Mount Rainier
card(ve(39)+.45,6)
VI=dict(jac='8B45C4',jac2='6E35A0',tro='2E3A5E',hair='7A4A32',skin='F0BFA0',hat='FFFFFF',band='E77C8A')
@shot(v(40)-.2)
def white(c,t,T):
    n=sm((T-wd(40,'became'))/1.6)*.8;rain_(c,t,1.,n);man_(c,'v1',t,560,1000,1.25,VI,w=(0,360,0,6.),hatless=False,pose=P(lean=.18,head=.12,bl=(1.,2.8,4.3)));fog(c,t*3,820,.55,mixc('FFFFFF','5A6A94',n),9,3);blow(c,t,90,'FFFFFF',.8,900);label(c,'SEVERE WEATHER',780,130,t-.4 if n<.1 else -1,74);label(c,'LOST OVERNIGHT',780,130,T-wd(40,'became')-.3,78,bg=YE)
@shot(v(41)-.2)
def hole(c,t,T):
    rain_(c,t,1.,.7,False);blow(c,t,70,'FFFFFF',.8,900,0,620);c.drawPath(poly([(-20,1200),(-20,600)]+[(x,600+20*sin(x*.005)) for x in range(0,1960,60)]+[(1960,1200)]),pt('E6EEF8'));[c.drawPath(poly(spline([(-20,700+i*110),(700,690+i*110),(1300,716+i*110),(1960,700+i*110)],20),False),ln('CBD8EA',8)) for i in range(4)]
    c.drawPath(smooth([(560,1010),(520,860),(640,730),(900,690),(1180,730),(1290,860),(1250,1010),(900,1030)],80),pt('7F97C4'));c.drawPath(poly([(1130,740),(1330,596),(1450,596),(1260,830)]),pt('7F97C4'));c.drawPath(smooth([(600,1000),(570,870),(680,766),(900,728),(1140,764),(1236,870),(1204,1000),(900,1016)],80),pt('A9BEE0'))
    man_(c,'v2',t,850,1000,1.,VI,hatless=False,pose=P(crouch=.95,bl=(1.2,3.1,4.8),gaze=(1,-.3),arm=(40,-34)));label(c,'WIND AND SNOW ABOVE',520,480,t-.6,56);label(c,'SHELTER IN A HOLE IN THE SNOW',800,130,T-wd(41,'sheltered'),68,bg=YE)
@shot(v(42)-.2)
def went(c,t,T):
    b=wd(42,'eventually')-.1;rain_(c,t,.85,.0);walkers(c,[(260+70*min(t,3.2)+170*i,980-26*(i%2)) for i in range(4)],t if T<b+.6 else 0,2.);fog(c,t*2,860,.45,'FFFFFF',7,4);blow(c,t,45,'FFFFFF',.6,600)
    if T>b:k=back((T-b)/.4);man_(c,'v3',t,1390,1000,1.1,VI,f=-1,hatless=False,pose=P(arm=((40,-20),(b-T+t+.3,.4,(56,-160))),bl=(1.,3.)));label(c,'FOUND',1390,510,T-b-.2,80,bg='9BE08A')
    label(c,'OUT WHEN THE WEATHER ALLOWED',780,130,t-.4,70,bg=YE)
@shot(v(43)-.2)
def phone_(c,t,T):
    rain_(c,t,1.);b=v(44)-.1;walkers(c,[(300+90*i,960) for i in range(3)],0,1.9);fog(c,t*2,840,1.*(1-.3*sm((T-b)/.5)),'F2F6FA',12,5,2.);label(c,'LOW VISIBILITY',780,130,t-.3 if T<b else -1,78)
    if T>b:
        k=back((T-b)/.4);c.save();c.translate(1080,600);c.scale(k,k);c.rotate(3*sin(t));rr(c,-170,-330,340,660,44,pt(NV));rr(c,-148,-296,296,590,22,pt('DDEBF5'));on=int(t*1.6)%3
        for i in range(4):rr(c,-96+i*52,-190-26*i,38,60+26*i,8,pt('2E9E4F' if i<=on and on<2 or i==0 else 'B4C2D2'))
        q=T-wd(44,'relay')
        if q>0:pin(c,0,70,q/.35,s=1.1);[c.drawCircle(-90+i*36,150,9,pt('46507A',sm((q-.2-.08*i)/.2))) for i in range(6)];[c.drawCircle(-90+i*36,196,9,pt('46507A',sm((q-.7-.08*i)/.2))) for i in range(6)]
        c.restore();label(c,'A PATCHY CALL',780,130,T-b if q<0 else -1,76);label(c,'LONG ENOUGH FOR HER COORDINATES',790,130,q if T<wd(44,"couldn't") else -1,66,bg=YE);label(c,'STILL HARD TO REACH',780,130,T-wd(44,"couldn't"),74)
@shot(v(45)-.2)
def hidden6(c,t,T):
    sky(c,[(0,'DDE6EE'),(300,'E6EDF3')]);c.drawPath(poly([(-20,1200),(-20,860),(700,560),(1960,260),(1960,1200)]),pt('F4F8FC'));c.drawPath(poly([(-20,1200),(-20,990),(700,760),(1960,560),(1960,1200)]),pt('E9F0F7'));q=sm((T-wd(45,'a person')-.3)/.8);c.save();c.saveLayerAlpha(None,int(255*(.06+.94*q)));dot_man(c,1230,660,1.7,VI['jac'],t,1.);c.restore();c.restore();walkers(c,[(360+90*i,940-26*i) for i in range(2)],0,1.9)
    fog(c,t*2,640,.8*(1-q),'FFFFFF',10,7,1.6);pulse(c,1230,590,110,130,T-wd(45,'a person')-.8);k=sm((T-wd(45,'surprisingly'))/.8);k>0 and c.drawLine(540,860,540+590*k,860-190*k,ln('E0453A',9));label(c,'A SURPRISINGLY SHORT DISTANCE',800,130,T-wd(45,'surprisingly')+.2,68,bg=YE)
@shot(v(46)-.2)
def landmarks(c,t,T):
    dots(c,'BFD6EA','AFC9E0',t);b=wd(46,'when')-.1
    for i,(s_,fn,a) in enumerate((('SHELTER',0,wd(46,'Shelter')+.1),('A COORDINATED SEARCH',1,wd(46,'a coord')),('FEW LANDMARKS',2,b+.6))):
        k=back((T-a)/.4);x=340+580*i
        if k<=0:continue
        panel(c,x,540,510,520,k)
        def g():
            c.translate(x,540);c.scale(k,k)
            if fn==0:rect(c,-260,-260,520,520,'8FA6CE');c.drawPath(poly([(-260,260),(-260,-40),(260,-60),(260,260)]),pt('F4F8FF'));c.drawPath(ell(0,140,150,96),pt('7F97C4'));c.drawPath(ell(0,150,110,70),pt('5E76A8'));dot_man(c,0,206,1.1,VI['jac'],t)
            if fn==1:rect(c,-260,-260,520,520,'E9F0F7');[c.drawLine(-260+j*104,-260,-260+j*104,260,ln('B9CADB',6)) for j in range(6)];[c.drawLine(-260,-260+j*104,260,-260+j*104,ln('B9CADB',6)) for j in range(6)];[rect(c,-256+(j%5)*104,-256+(j//5)*104,96,96,OR,.4) for j in range(int(max(0,(T-a-.3)*4))%26)]
            if fn==2:rect(c,-260,-260,520,520,'F4F8FC');fog(c,t*3,0,.9,'DCE5EE',5,8);question(c,0,20,240,(T-a-.4)/.4)
        clip_(c,x-235*k,540-240*k,470*k,480*k,24,g);label(c,s_,x,860,T-a-.15,54,bg=(YE,OR,'FFFFFF')[i])
    label(c,'WHAT CAN MAKE THE DIFFERENCE',800,130,t-.5,68)
@shot(v(47)-.2)
def volun(c,t,T):
    b=v(48)-.1;rain_(c,t,.6);n=2+min(5,int(max(0,T-wd(47,'volunteers')+.4)/.4));H=(OR,OR,'2E9E8C','E8A23E','8B5FC4','3E78B8','E77C8A')
    for i in range(n):dot_man(c,300+190*i,1000-22*(i%2),2.2,H[i],t,0.,step=0)
    label(c,'VOLUNTEERS JOIN THE SEARCH',780,130,t-.5 if T<b else -1,72,bg=YE);label(c,'THE MOUNTAIN SETS THE CONDITIONS',790,130,T-b,68);blow(c,t,30+int(60*sm((T-b)/1.5)),'FFFFFF',.7,700);fog(c,t*2,760,.6*sm((T-b)/2),'F2F6FA',9,9,1.6)
@shot(v(49)-.2)
def clears(c,t,T):
    k=1-sm((t-.4)/2.6);rain_(c,t,k);fog(c,t*3,640,k,'F2F6FA',12,10,2.4);walkers(c,[(420+190*i,1000-16*(i%2)) for i in range(4)],0,2.);dot_man(c,1500,930,1.7,VI['jac'],t,1.) if k<.5 else 0;pulse(c,1500,860,110,130,t-2.7);label(c,'A BREAK IN THE WEATHER',780,130,t-.4,74,bg=YE)
# ================================================================ 5 Sol Duc
card(ve(49)+.45,5)
TB=dict(jac='3E78B8',jac2='2F6098',tro='5B4A3E',hair='4A3226',skin='F0BFA0',short=1)
DY=('FRI','SAT','SUN','MON','TUE','WED')
@shot(v(50)-.2)
def fri(c,t,T):
    olym(c,t,60*t);b=v(51)-.1;man_(c,'s1',t,420,1000,1.35,TB,w=(0,400,0,7.),pose=P(bl=(1.3,4.,6.)));label(c,'TIM BAILEY',760,120,t-.4 if T<wd(50,'three') else -1,76);label(c,'THE PLAN: THREE DAYS',760,120,T-wd(50,'three') if T<b else -1,74);label(c,'FRIDAY MORNING, AURORA RIDGE TRAILHEAD',780,120,T-b-.1,62,bg=YE)
RT_=[(-560,180),(-380,-60),(-120,-190),(160,-210),(400,-120),(470,60),(330,200),(60,240),(-240,250),(-520,210)]
@shot(v(52)-.2)
def route(c,t,T):
    dots(c,'DDEFC8','CFE4B8',t);K=[(v(52)+.6,.0),(wd(52,'Aurora'),.02),(wd(52,'and Happy'),.3),(wd(52,'then'),.52),(wd(52,'by Sunday'),.97),(ve(52),1.)];k=0.
    for (a,p),(b,q) in zip(K,K[1:]):
        if T>=a:k=lerp(p,q,min(1,(T-a)/(b-a)))
    topo(c,900,590,1360,780,back((t-.1)/.4),12,'DCEBC4','A2BE82',lambda:(c.drawPath(poly(spline([(-680,330),(-240,268),(60,262),(330,222),(690,260)],30),False),ln('6FC0CF',22)),path_(c,RT_,k,'E0453A',12),pin(c,-560,180,(t-.4)/.35,'3E8FC9')))
    label(c,'AURORA RIDGE',620,330,T-wd(52,'Aurora')-.1,54);label(c,'HAPPY LAKE RIDGE',1270,340,T-wd(52,'Happy'),54);label(c,'NORTH FORK SOL DUC',800,924,T-wd(52,'North'),54);label(c,'BACK BY SUNDAY AFTERNOON',760,110,T-wd(52,'by Sunday'),70,bg=YE)
def drain(c,t,cam=0.):
    olym(c,t,300,False);c.drawPaint(pt('DDEFC8',.35));c.drawPath(poly([(-20,1200),(-20,330),(420,350),(560,420),(760,860),(900,985),(1420,985),(1600,800),(1740,480),(1960,430),(1960,1200)]),pt('7C6A4E'));c.drawPath(poly([(-20,330),(420,350),(560,420),(560,452),(420,384),(-20,364)]),pt('6FA05A'));c.drawPath(poly([(1740,480),(1960,430),(1960,464),(1746,520)]),pt('6FA05A'));[boulder(c,x,y,w,w*.5,k,60+i) for i,(x,y,w,k) in enumerate(((690,770,120,'8E8674'),(900,1000,160,'9A927F'),(1430,1000,180,'8E8674'),(1640,770,110,'9A927F')))];[fern(c,x,y,.55,t) for x,y in((180,345),(360,356),(1860,460))];rect(c,940,990,460,24,'6FC0CF')
@shot(v(53)-.2)
def fell(c,t,T):
    drain(c,t);b=wd(53,'he fell');q=sm((T-b)/1.5);X=spline([(500,384),(620,520),(740,800),(880,960),(1040,985)],30);p=X[int(q*(len(X)-1))]
    if q<1:c.save();c.translate(float(p[0]),float(p[1]));c.rotate(24*sin(pi*q));dot_man(c,0,0,2.,TB['jac'],t,0.);c.restore()
    else:man_(c,'s2',t,1040,1000,1.05,TB,pose=P(crouch=.92,gaze=(1,.8),head=.16,arm=((40,-10),(.1,.1,(66,-6))),bl=(1.,3.,5.)))
    k=sm((T-wd(53,'about'))/1.2);c.drawLine(300,384,300,384+600*k,ln('E0453A',10));k>.9 and (c.drawLine(270,384,330,384,ln('E0453A',10)),c.drawLine(270,984,330,984,ln('E0453A',10)));label(c,'ABOUT 150 FEET',300,680,T-wd(53,'150')+.1,58,bg=YE);label(c,'SATURDAY',780,120,t-.2 if T<wd(53,'and injured') else -1,80);label(c,'AN INJURED ANKLE',780,120,T-wd(53,'and injured'),74,bg=YE)
@shot(v(54)-.2)
def visible(c,t,T):
    b=wd(54,'he stayed')-.1;drain(c,t);man_(c,'s3',t,1130,1000,1.25,TB,pose=P(crouch=.9,bl=(1.,3.,5.),gaze=(1,-.7),head=(.1,(b-T+t+1.8,.5,-.12)),arm=((44,-6),(b-T+t+2.,.4,(50,-160)),(b-T+t+2.8,.3,(74,-140)),(b-T+t+3.2,.3,(46,-165)))));label(c,'HE COULDN’T GET OUT',780,120,t-.3 if T<b else -1,74);label(c,'HE STAYED IN PLACE',780,120,T-b if T<wd(54,'tried') else -1,74,bg=YE);label(c,'…AND TRIED TO BE SEEN',780,120,T-wd(54,'tried'),74,bg=YE);T>wd(54,'tried') and pulse(c,1130,870,190,200,T-wd(54,'tried'))
@shot(v(55)-.2)
def week5(c,t,T):
    dots(c,'2F6B57','387762',t);w_=lambda i,s:T-wd(i,s);days(c,[('FRI',t-.3,'DDEFC8','LEFT'),('SAT',t-.5,'FFB3A0','FALL'),('SUN',w_(55,'overdue'),YE,'OVERDUE'),('MON',-1,YE,''),('TUE',w_(56,'search'),OR,'SEARCH'),('WED',w_(56,'Wednesday')+.4,'9BE08A','RESCUE')],520,t+.6,280)
    x=260;[person_icon(c,260+280*min(4.4,1+max(0,(T-v(55))*.62)),770,1.5,CY)];c.drawLine(540,860,540+280*min(3.4,max(0,(T-v(55))*.62)),860,ln(CY,14));label(c,'ON HIS OWN SINCE SATURDAY',860,950,t-1.2,62);label(c,'THE LONG WAIT',780,200,t-.4,80,bg=YE)
@shot(wd(56,'helicopter')-.1)
def lift5(c,t,T):
    b=v(57)-.1;drain(c,t);x=lerp(-420,1060,sm(t/2.));u=sm((t-2.1)/1.);r=lerp(lerp(60,430,u),220,sm((t-3.4)/1.6));heli(c,x,350,1.15,t,tilt=6*(1-sm((t-1.3)/.7)),rope=r if t>2. else 0,load=rider if t>3.3 else None);t<3.3 and man_(c,'s4',t,1130,1000,1.1,TB,pose=P(crouch=.85,gaze=(1,-1),head=-.12,bl=(1.,)));label(c,'WEDNESDAY: LIFTED OUT',620,120,t-.3 if T<b else -1,72,bg=YE);label(c,'THEN A MEDICAL EXAMINATION',640,120,T-b,66)
@shot(v(58)-.2)
def close5(c,t,T):
    b=wd(59,'while')-.15;dots(c,'F0D9B8','E8CDA6',t);q=sm((T-b)/.9)
    if q<1:c.save();c.translate(0,-1000*q);topo(c,900,580,1200,700,back(t/.4),12,'DCEBC4','A2BE82',lambda:(pin(c,-90,60,(T-v(59)+.2)/.35,'3E8FC9',1.2),pin(c,110,30,(T-wd(59,'relatively'))/.35,'E0453A',1.2),T>wd(59,'close') and c.drawLine(-60,66,80,40,ln('E0453A',9))));label(c,'A LONG WAIT IN PERSPECTIVE',800,110,t-.3 if T<v(59)-.1 else -1,68);label(c,'CLOSE ON A MAP',800,110,T-v(59),72,bg=YE);c.restore()
    if q>0:
        c.save();c.translate(0,1100*(1-q));rect(c,-20,-20,1960,1140,'CFE6C2');c.drawPath(poly([(-20,1200),(-20,700),(260,690),(420,420),(560,560),(700,980),(860,1000),(1000,560),(1120,300),(1290,520),(1420,900),(1600,960),(1960,940),(1960,1200)]),pt('6F8F5E'));c.drawPath(poly([(1120,300),(1290,520),(1420,900),(1500,1200),(1130,1200)]),pt('557548'));dot_man(c,180,700,2.,OR,t);dot_man(c,1640,962,2.,TB['jac'],t,1.);path_(c,[(180,650),(420,370),(700,930),(860,950),(1120,250),(1420,850),(1600,900)],sm((T-b-.4)/2.2),'E0453A',11);label(c,'HARD TO REACH ON THE GROUND',760,120,T-b-.3,70,bg=YE);c.restore()
# ================================================================ 4 Seven Stream
card(ve(59)+.45,4)
FI=dict(jac='E8A23E',jac2='C98430',tro='3A4A7A',hair='6B4A34',skin='F2C9A8',short=1)
@shot(v(60)-.2)
def sept(c,t,T):
    seven(c,t,0.,30*t);rr(c,330,690,260,150,12,pt('6B4E36'));rect(c,350,840,22,170,'5B4334');rect(c,548,840,22,170,'5B4334');text(c,'TRAIL',460,784,64,'F6E9CF');label(c,'JERREN FISHER',760,120,t-.4 if T<wd(60,'in Olympic') else -1,74);label(c,'OVERDUE',760,120,T-wd(60,'in Olympic') if T<wd(60,'in September') else -1,80,bg=YE);label(c,'SEPTEMBER 2021',760,120,T-wd(60,'in September')-.1,78)
    k=back((t-1.)/.4)
    if k>0:c.save();c.translate(1180,640);c.scale(k,k);rr(c,-230,-210,480,450,24,pt(NV,.2));rr(c,-240,-220,480,450,24,pt('FFFFFF'));rr(c,-240,-220,480,96,24,pt('E0453A'));[(rr(c,-206+(i%7)*60,-96+(i//7)*74,48,56,8,pt('E3E8F0' if i>t*7-7 else 'C9D6EA'))) for i in range(28)];c.restore()
@shot(v(61)-.2)
def aweek(c,t,T):
    dots(c,'4A4482','54509A',t);a=[('…',t-.2,'C9C4EE',''),('MON',t-.3,'C9C4EE',''),('TUE',t-.4,'C9C4EE',''),('WED',t-.5,'C9C4EE',''),('THU',T-wd(62,'Thursday')+.5 if T>v(62) else t-.6,OR if T>wd(62,'Thursday')-.5 else 'C9C4EE','SEARCH' if T>wd(62,'Thursday')-.5 else ''),('FRI',t-.7,'C9C4EE',''),('SAT',t-.8,'C9C4EE',''),('SUN',T-wd(61,'finally'),'9BE08A','RESCUE')];days(c,a,540,t+.5,222,None,62)
    k=sm((T-wd(61,'missing'))/1.4);c.drawLine(190,730,190+1500*k,730,ln(CY,14));label(c,'MISSING FOR ABOUT A WEEK',860,830,T-wd(61,'about'),66,bg=YE);label(c,'THE SEARCH BEGAN ON THURSDAY',800,260,T-v(62),66)
@shot(v(63)-.2)
def changing(c,t,T):
    k=.5+.5*sin(t*1.1-1.4);seven(c,t,k);stormc(c,t,k,60,'5E6884');walkers(c,[(340+46*t+180*i,1000-20*(i%2)) for i in range(5)],t,2.);k>.55 and rainf(c,t,int(90*(k-.45)));label(c,'WORKING AROUND CHANGING WEATHER',790,300,t-.4,66,bg=YE)
@shot(v(64)-.2)
def voice4(c,t,T):
    b=v(65)-.1;seven(c,t,.45);[dot_man(c,300+110*i,1000,2.3,OR,t,1. if i==1 else 0.) for i in range(2)];a=(t%2.8);[echo(c,440,800,a/1.3,900,'FFFFFF',12,3,-50,25)];echo(c,1560,640,(a-1.3)/1.3,900,YE,12,3,130,205);label(c,'“HELLO?”' if 0 else 'VOICE CONTACT',780,130,t-.4 if T<b else -1,80,bg=YE);clock(c,960,420,170,4.6,back((T-b)/.4));label(c,'SUNDAY, 4:36 P.M.',960,680,T-wd(65,'4:36'),74,bg=YE)
@shot(v(66)-.2)
def direct(c,t,T):
    b=wd(66,'and a storm')-.1;dots(c,'4A4482','54509A',t)
    topo(c,560,580,860,700,back(t/.4),14,'D6E4D8','9DB8A6',lambda:([arrow(c,p,q,OR,sm((T-wd(66,'more than')+.3-.3*i)/.8),18) for i,(p,q) in enumerate((((-400,-250),(-110,-60)),((400,-240),(120,-50)),((-60,320),(0,110))))],pulse(c,0,20,80,64,t-.8)))
    if T>b:
        k=back((T-b)/.4);panel(c,1450,580,700,700,k)
        def g():c.translate(1450,580);c.scale(k,k);c.translate(-960,-560);c.save();c.translate(960,560);c.scale(.72,.72);c.translate(-960,-560);z=1-sm((T-wd(66,'Sunday')+.2)/1.);seven(c,t,z);stormc(c,t,z,70);z>.3 and rainf(c,t,60);heli(c,960,lerp(260,905,sm(z*1.4)),1.,t if z<.9 else 0);z>.6 and crossed(c,960,790,.9,9,'E0453A');c.restore()
        clip_(c,1450-325*k,580-325*k,650*k,650*k,24,g);label(c,'STORM: NO FLYING',1440,990,T-b-.2 if T<wd(66,'until') else -1,60);label(c,'SUNDAY EVENING: CLEARED TO FLY',1360,990,T-wd(66,'until'),54,bg='9BE08A')
    label(c,'IN FROM MORE THAN ONE DIRECTION',700,130,t-.5,64,bg=YE)
def hill4(c,t,st=0.):seven(c,t,st);c.drawPath(poly([(700,1200)]+[(x,1010-.42*(x-700)+18*sin(x*.012)) for x in range(700,1961,40)]+[(1960,1200)]),pt('48776E'));[fir(c,x,1016-.42*(x-700),.62,'2C5650',t) for x in(980,1130,1690,1830)];c.drawPath(poly(spline([(760,1100),(1000,1050),(1300,1060),(1960,1010)],20),False),ln('8FC8D8',16))
@shot(v(67)-.2)
def spotted(c,t,T):
    hill4(c,t);y=1010-.42*710;dot_man(c,1410,y+10,1.7,FI['jac'],t,1.);k=sm((t-1.)/1.);q=lerp(760,1410,k);c.save();c.drawCircle(q,lerp(500,y-50,k),190,ln(YE,16));c.restore();[dot_man(c,240+110*i,1000,2.2,OR,t) for i in range(2)];label(c,'SPOTTED ON A HILLSIDE',640,130,T-wd(67,'on a')+.2,72,bg=YE)
@shot(v(68)-.2)
def lift4(c,t,T):
    hill4(c,t);y=1020-.42*710;x=lerp(-420,1330,sm(t/2.));r=lerp(lerp(60,y-430,sm((t-2.)/.9)),180,sm((t-3.2)/1.8));heli(c,x,270,1.05,t,tilt=6*(1-sm((t-1.3)/.7)),rope=r if t>1.9 else 0,load=rider if t>3.1 else None);t<3.1 and dot_man(c,1410,y,1.7,FI['jac'],t,1.);label(c,'HOISTED OUT',620,130,t-.4 if T<wd(68,'and the park') else -1,76,bg=YE);label(c,'IN STABLE CONDITION',620,130,T-wd(68,'and the park')-.3,74,bg='9BE08A')
@shot(v(69)-.2)
def silent(c,t,T):
    b=v(70)-.1;dots(c,'E3D3EE','D8C5E6',t);guide(c,'si',t,330,s=1.5,at=(1.,b-T+t+.8));report(c,1060,600,1.05,t,back(t/.4),7,(0,1,2) if T>b else ());label(c,'FROM CONTACT TO EVACUATION',780,130,t-.5 if T<b else -1,66);label(c,'HIS DAYS ALONE: NOT DESCRIBED',780,130,T-b,66,bg=YE);T>b and pulse(c,1056,490,250,130,T-b-.3)
@shot(v(71)-.2)
def three4(c,t,T):
    dots(c,'4A4482','54509A',t);label(c,'THREE STEPS',800,130,t-.3 if T<v(75)-.1 else -1,78,bg=YE);label(c,'EACH ONE SOLVED A PART',800,130,T-v(75),72,bg=YE)
    for i,(s_,a) in enumerate((('1. VOICE',v(72)),('2. SIGHT',v(73)),('3. LIFT',v(74)))):
        k=back((T-a)/.4);x=350+580*i
        if k<=0:continue
        panel(c,x,560,520,560,k)
        def g():
            c.translate(x,560);c.scale(k,k);rect(c,-260,-280,520,560,('BFB4E6','F0C0B0','C6D8F0')[i]);c.drawPath(poly([(-260,280),(-260,150),(260,60),(260,280)]),pt('4E7C78'))
            if i==0:dot_man(c,-160,190,1.8,OR,t,1.);[echo(c,-120,70,((t+.8*j)%1.9)/1.6,420,'FFFFFF',11,2,-60,20) for j in(0,1)]
            if i==1:dot_man(c,70,108,1.8,FI['jac'],t,1.);c.drawCircle(70,30,130+5*sin(t*3),ln(YE,14))
            if i==2:heli(c,-10,-130,.62,t,rope=200,load=rider)
        clip_(c,x-240*k,560-260*k,480*k,520*k,24,g);label(c,s_,x,910,T-a-.15,68,bg=('FFFFFF',YE,'9BE08A')[i])
