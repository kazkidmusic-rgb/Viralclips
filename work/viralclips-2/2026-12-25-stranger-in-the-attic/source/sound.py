exec(open('src/sfx.py').read())
# music: a slow music-box tune written for this video
mel=[(0,69),(3,72),(5,71),(6,64),(9,69),(11,68),(12,65),(15,69),(17,67),(18,64),(21,68),(24,69),(27,76),(29,74),(30,72),(33,71),(36,68),(39,64),(42,69)]
A1,E1,F1,D1=(45,52,57,60),(44,52,56,59),(41,53,57,60),(50,53,57,62)
har=[(0,A1,6),(6,E1,6),(12,F1,6),(18,E1,6),(24,A1,6),(30,D1,6),(36,E1,6),(42,A1,6)]
end=C['end'];h=Z(5)+.92
tune(mel,har,.62,48,end-.2,quiet=((C['wrong'],C['six']),))
drone([(0,.04),(C['none'],.08),(C['gruber'],.02),(C['prints'],.06),(C['attic'],.12),(C['wrong'],.2),(h-.1,.27),(h,.3),(C['six']-.1,.15),(C['six'],.12),(C['found'],.05),(C['more'],.08),(C['signs'],.12),(C['cow'],.05),(C['food'],.07),(C['stayed'],.2),(C['today'],.03),(C['file'],.1),(end,.02)])
wind([(0,.17),(C['none'],.15),(C['gruber'],.1),(C['prints'],.12),(C['attic'],.05),(C['wrong'],.03),(C['six'],.17),(C['found'],.12),(C['more']-.05,.08),(C['more'],.01),(C['signs'],.13),(C['cow'],.02),(C['food'],.01),(C['stayed'],.15),(C['today'],.12),(C['file'],.02),(end,0)])
scr(0,1.1,.09)
for k in('none','gruber','prints','attic','six','found','signs','cow','food','stayed','today'):scr(C[k],.35,.045)
for i in range(16):crunch(.75+i*.2,.34);thud(.75+i*.2,.12,80,22)
scr(C['none']+.8,.5,.12);scr(C['none']+1.5,.45,.12);thud(C['gruber']+.25,.6,60,7);[crunch(C['gruber']+1.2+i*.55,.25) for i in range(4)]
creak(C['prints']+.6,.5,60,70,.1);bow(C['prints']+1.4,2.0,.03,520,505,3)
for i in range(7): # slow steps overhead
    a=A(3)+1.1+i*.62;thud(a,.75,72,9);creak(a+.12,.42,26+i*2,44,.3)
breath(C['attic']+.6,.2,1.0);bow(C['attic']+2.5,3.0,.022,700,720,3)
beat(C['wrong']+.2,.4);beat(C['wrong']+1.05,.42);beat(C['knew']+.3,.46);beat(C['knew']+1.05,.5);creak(C['wrong']+.5,1.0,18,30,.3)
thud(C['knew']+.35,.6,64,8);creak(Z(5)+.1,.75,22,60,.42);nails(Z(5)+.25,.5,.09)
scare(h,.9);thud(h,1.4,110,14);whoosh(C['six']-.75,.7,.25)
for i in range(6):tick(A(6)+.7+(i+1)*.42-.02,.4,1300);thud(A(6)+.7+(i+1)*.42,.3,50,6)
[crunch(C['found']+.1+i*.21,.28) for i in range(11)];thud(A(7)+2.8,.3,120,20)
[scr(C['more']+.2+i*.62,.42,.07) for i in range(5)];bow(C['more']+1.6,1.9,.025,560,590,3)
bow(C['signs']+.8,3.2,.03,480,466,4);scr(C['signs']+1.3,.6,.12)
def moo(at,d,g):n=int(d*sr);x=X(d);f=np.interp(x,[0,d*.3,d*.7,d],[118,146,140,104]);p=np.cumsum(f)/sr;y=2*(p%1)-1;put(fx,(bp(y,220,620)+.5*lp(y,240))*fade(n,.25,.4),at,g)
moo(C['cow']+.35,1.5,.22);[crunch(C['cow']+.4+i*.4,.12) for i in range(4)]
tick(C['food']+.3,.5,2300);tick(C['food']+.55,.35,2700);creak(C['food']+1.2,1.0,30,44,.18)
steps(C['stayed']+.9,3,.6,.5,64);creak(C['stayed']+1.3,1.4,20,36,.3);bow(C['stayed']+1.3,3.2,.045,640,680,5);breath(C['stayed']+2.6,.3,1.4);growl(C['stayed']+1.6,1.6,.28,34)
thud(C['file']+1.12,1.1,66,8);bow(C['file']+1.1,2.6,.03,420,415,4)
mix(h,end,(57,64,69,72,76))
