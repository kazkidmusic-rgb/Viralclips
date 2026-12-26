exec(open('src/sfx.py').read())
music(547,'odd',.52,-1)
dr(open=.12,hero=.03,closed=.12,books=.06,alleged=.17,spread=.07,but=.04,park=.01,last=.12)
waves([(0,at('open','beneath'),.35),span('hero',.1),span('last',.2)]);wind([(0,.2),(C['hero'],.08),(C['closed'],.35),(C['books'],.02),(C['but'],.12),(C['park'],.05),(C['last'],.2),(C['end'],.02),(D,0)]);scr(0,1.1,.09);[scr(C[k],.35,.045) for k in('books','spread','but')]
def radar(a,b,g=.04):
    while a<b:tone(a,.5,g,880,860);creak(a+.2,.9,30,38,.25);a+=1.9
radar(.7,at('open','beneath')-.4);radar(C['hero']+.4,C['closed']-.4,.03);radar(at('last','But on')+.2,C['end']-.5,.03)
B=at('open','beneath');motor(B,2,.08,85);[beep(B+.6+i*.6,1100,.025,.08) for i in range(3)]
thud(at('closed','The gates')+.1,1.2,90,10);creak(at('closed','The gates')-.4,.8,60,90,.5);steps(at('closed','And people')-.1,4,.35,.4,90);page(C['books']+.6,.6);scr(at('books','He said'),1.6,.15)
I=at('alleged','a strange');V=at('alleged','and even');noisebed(np.sign(np.sin(2*np.pi*60*T0))*.05+.05*np.sin(2*np.pi*120*T0),[(C['alleged'],I,.8)]);[thud(I+i*.17+.02,1.2,46,8) for i in range(7)];growl(I+.3,1.1,.09,38);rev(V-.1,1.4,.16);[tick(V+.2+i*.17,2.2,2200-i*110) for i in range(9)]
[tick(C['spread']+.1+i*.2,2,1300+i*90) for i in range(8)];Q=at('spread','and then to');[tick(Q+i*.055,.8,1800) for i in range(int((C['but']-Q)/.055))]
[thud(C['but']+.3+i*.5,.7,110,18) for i in range(3)];[crunch(C['but']+.4+i*.5,.5) for i in range(3)];thud(at('but','There is no')+.1,1,115,16);birds([span('park',.05)]);[crunch(C['park']+.2+i*.4,.25) for i in range(8)];gull(C['park']+.8)
rev(at('last','The secret'),1.2,.1);whisper(at('last','a legend')-.2,1.2,.17);[thud(at('last','why it')+.3+i*.3,.7,48,9) for i in range(3)]
done('odd')
