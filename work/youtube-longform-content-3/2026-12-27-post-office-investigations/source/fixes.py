"""corrected places and things: doors that people fit through, coupled trains, parked cars and letters that can be read"""
from z import *
from b1 import mailbox
from readable import rows_
del __file__
def usps2(c,x,y,s,t,sign_='POST OFFICE',h='C9694A',snow=0.):
    """the post office with a door of 2.4 m: 1.4 times the person who stands in front of it"""
    G(c,x,y,s);rect(c,-330,-350,660,350,h);[c.drawLine(-330,-24-34*i,330,-24-34*i,ln(dk(h,.14),4)) for i in range(10)];fill(c,poly([(-380,-340),(380,-340),(300,-470),(-300,-470)]),'5A5E70',12,.2);snow>0 and c.drawPath(smooth([(-392,-336),(-350,-420),(-308,-484),(-150,-494),(0,-490),(150,-496),(308,-484),(350,-420),(392,-336),(330,-372),(230,-352),(120,-384),(0,-360),(-120,-386),(-230,-350),(-330,-374)],50),pt('F6FAFF'));rr(c,-200,-332,400,56,8,pt('2F5EA8'));text(c,sign_,0,-288,46,'FFFFFF');rr(c,-72,-262,144,262,6,pt('2E3850'));rr(c,-62,-252,124,252,4,pt('3E4A66'));rr(c,-46,-236,92,110,4,pt('BFE0EE'));c.drawCircle(46,-108,7,pt('E8C27A'))
    [(rr(c,q,-236,130,116,6,pt('F4F6F8')),rr(c,q+10,-226,110,96,4,pt('9CD0EA')),c.drawLine(q+65,-226,q+65,-130,ln('F4F6F8',6))) for q in(-250,120)];c.restore()
def street(c,t):
    sky(c,[(0,'8FCFE6'),(420,'DCEFEF')]);clouds(c,t,12,110,n=4);wavy(c,640,'7FA868',16,.004,.6);rect(c,-20,760,1960,400,'9AC07A');usps2(c,700,900,1.88,t);rect(c,-20,898,1960,60,'C9C4B8');rect(c,-20,952,1960,240,'8A8F98');[rect(c,i*230,1046,120,10,'F3E3A8') for i in range(9)]
def marb(c,t):
    sky(c,[(0,'8FCFE6'),(420,'DCEFEF')]);clouds(c,t,12,110,n=4);wavy(c,640,'7FA868',16,.004,.6);[(c.drawPath(tube([(x,780),(x+4,470)],[20,14]),pt('6B4A34')),c.drawCircle(x,360,150,pt('5E9450')),c.drawCircle(x-80,430,110,pt('6BA35A'))) for x in(1660,)];rect(c,-20,760,1960,400,'9AC07A');usps2(c,700,900,1.88,t);rect(c,-20,898,1960,60,'C9C4B8');rect(c,-20,952,1960,240,'8A8F98');[rect(c,i*230,1046,120,10,'F3E3A8') for i in range(9)]
def snowoff(c,t,door_=0.):
    sky(c,[(0,'A9C4DC'),(300,'C6D8E8'),(560,'E8EEF2')]);wavy(c,640,'C6D4E0',22,.003,.4);[fir(c,x,700+14*sin(x),1.5,'6E8A94',t,True) for x in range(1440,1960,150)];wavy(c,760,'F2F7FC',12,.004,1.);usps2(c,640,900,1.88,t,snow=1);rect(c,-20,896,1960,300,'EAF1F8');[c.drawPath(ell(160+i*360,1060+(i%2)*20,240,16),pt('DCE7F2')) for i in range(6)]
def couple(c,x0,x1,y,s=1.):c.drawLine(x0,y-40*s,x1,y-40*s,ln('23233A',16*s));c.drawCircle((x0+x1)/2,y-40*s,13*s,pt('4A4258'))
def night(c,x,d,t,n=4):
    """one coupled train: the engine in front, the cars behind it, all wheels on the same rail"""
    for i in range(n):
        X=x-775-700*i;couple(c,X+320,X+(470 if i==0 else 380),900);rcar(c,X,900,1.,d,('5E3A3E','6A4034','4E3A4E')[i%3])
    diesel(c,x,900,1.,d,t)
TY,TS=800,1.12
def trainat(c,t,x,smoke_=.6,op=0.):
    """the 1924 train: engine in front, two cars behind it, visible couplings, one rail"""
    rails(c,TY+2)
    for i in range(2):
        X=x+360*TS-705*TS*i;couple(c,X+320*TS,X+400*TS,TY,TS);rcar(c,X,TY,TS,x,('5E3A3E','4E3A4E')[i],name='');G(c,X,TY,TS);text(c,'U.S. MAIL',224,-104,34,'F3E3C8');c.restore();G(c,X,TY,TS);rr(c,-48,-214,96,168,4,pt('241A26' if op>0 and i==0 else dk(('5E3A3E','4E3A4E')[i],.18)));op>0 and i==0 and rr(c,-48+90*op,-214,96,168,4,pt('74504E'));c.restore()
    steamer(c,x+1105*TS,TY,1.02*TS,x,t,smoke_=smoke_)
def path_(c,y=965,h=56):c.drawPath(ell(960,y,1300,h),pt('C2B67E',.75))
def car(c,x,g,s,t=0.,v=0.):police30(c,x,g+8*s*2.05,s*2.05,0.,v,fx=-1)          # t = 0: the two lamps do not flash
def real(c,x,y,t,head,R,sig=None,w=560,h=700,s=.98,fn=None,tag='ENLARGED · OUR OWN WORDS',y0=-190):
    """the letter from somebody's hand, large and readable. We do not have the original, so the label says the words are ours"""
    k=back(t/.35);board(c,x,y,w,h,k,tag)
    if k>.8:
        G(c,x,y-4,s*min(1,k));rect(c,-220,-316,440,632,'FFF8E6')
        if head:sz=min(66,66*380/max(1,font(66).measureText(head)));text(c,head,0,-232,sz,'4A3A34');rect(c,-176,-206,352,5,'C9B48A')
        rows_(c,R,-180,y0,364,t-.1)
        if sig is not None and sig>0:
            q=spline([(-150,244),(-110,166),(-84,256),(-50,200),(-20,244),(10,206),(44,246),(80,190),(110,242),(170,220)],90);n=int(90*min(1,sig/1.1));n>1 and c.drawPath(poly(q[:n],False),ln('22408A',12))
        fn and fn(c);c.restore()
def cheque(c,x,y,s):
    G(c,x,y,s,-2);rr(c,-182,-82,380,180,10,pt(NV,.2));rr(c,-190,-90,380,180,10,pt('D6E6EE'));text(c,'CHECK',-168,-48,40,'2F5A7A',al='l');text(c,'Pay to the bearer',-168,2,30,'46507A',al='l');rr(c,60,-28,112,40,4,pt('FFFFFF'));text(c,'$ $ $',116,2,30,'46507A');c.drawLine(-168,58,-40,58,ln('7A94AC',4));c.restore()
def doorway(c,fn,op=1.):
    """the diner door stands open; fn draws people outside, only visible inside the opening"""
    w,H_=.95*M*1.4,2.1*M*1.4;x=1690;rect(c,x-w/2-14,852-H_-14,w+28,H_+14,dk('7A4A2E',.3));rect(c,x-w/2,852-H_,w,H_,'BFD8E0');rect(c,x-w/2,852-90,w,90,'A9B4B4');c.save();c.clipRect(skia.Rect.MakeXYWH(x-w/2,852-H_,w,H_));fn(c);c.restore();rr(c,x-w/2-w*.12,852-H_,w*.14,H_,4,pt('7A4A2E'))
