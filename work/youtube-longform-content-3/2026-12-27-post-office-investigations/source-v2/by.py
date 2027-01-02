from y import *
from PIL import Image
sf=skia.Surface(1920,1080);c=sf.getCanvas()
def f1():room(c,1.);[who(c,'a%d'%i,1.,150+i*180,960,1.,q) for i,q in enumerate((HERZ,LAW,CLRK,ENN,OIG,SHE,INS12,CALL,PAL,COP))]
def f2():room(c,1.);[who(c,'b%d'%i,1.,150+i*180,960,1.,q) for i,q in enumerate((OLD_,FAHY,C24,C24b,PM79,IN79,IN79b,STR,TH[0],TH[1]))]
T=[lambda:(mailcar(c,1.),sack(c,300,960,1.),parcel(c,560,960,180,130),coffin(c,1000,960,1.),lamp(c,1.),dim(c,.5)),lambda:(nightland(c,1.),rails(c,900),rcar(c,300,900,1,30),rcar(c,1000,900,1,30),diesel(c,1650,900,.9,30,1.)),lambda:(nightland(c,1.),rails(c,900),rcar(c,500,900,1,30),steamer(c,1250,900,1.2,30,1.)),lambda:(room(c,1.),env(c,200,300,1.),env(c,500,300,1.,back_=True),letter(c,850,420,.9,sig=2.),wst(c,1300,350,1.),wst(c,1650,350,1.,fake=1.),bill(c,250,900,1.),check_(c,640,900,.9),cal(c,1000,900,.8,'2020','YEAR')),f1,f2,
lambda:(court(c,1.),judge(c,1.),gavel(c,1240,516,1.),desk_(c,100,900,700)),lambda:(usmap(c,m:=Mp(-103,44,19)),city(c,m,-87.6,41.9,'CHICAGO',1.),city(c,m,-122.3,47.6,'SEATTLE',1.)),lambda:(atlantic(c,m:=Mp(-42,42,17)),steamship(c,900,600,1.,1.),city(c,m,-.1,51.5,'LONDON',1.),city(c,m,-90.2,38.6,'ST. LOUIS',1.)),
lambda:(snowwood(c,1.),usps(c,600,900,1.,1.,snow=1),safe(c,1300,900,1.),safe(c,1600,900,1.,wet=1.,t=1.),foots(c,[(200,1000),(900,1000),(1700,700)],99)),lambda:(under_ice(c,1.,hole=(900,400)),diver(c,800,700,1.2,1.),safe(c,1300,1000,1.)),lambda:(room(c,1.),police30(c,400,960,1.2,1.),ball(c,900,900,1.,1.),bunch(c,1200,500,1.4),orange(c,1400,500,60),silh(c,1600,900,1.2),hand(c,1250,850,1.),hand(c,1250,250,1.,missing=True))]
O=Image.new('RGB',(3*800,4*450))
for i,f in enumerate(T):c.resetMatrix();c.save();f();c.restore();c.resetMatrix();O.paste(Image.fromarray(sf.toarray(colorType=skia.kRGBA_8888_ColorType)[...,:3]).resize((800,450),1),(i%3*800,i//3*450))
O.save('by.jpg',quality=90)
