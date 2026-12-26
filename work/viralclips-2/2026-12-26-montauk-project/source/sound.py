exec(open('src/sfx.py').read())
music(547,'odd',.52,-1)
drone([(0,.12),(at('open','beneath'),.16),(C['alleged'],.17),(C['name'],.14),(C['hero'],.03),(C['books'],.06),(C['spread'],.07),(C['but'],.02),(C['real'],0),(C['claims'],.13),(C['last'],.13),(C['end'],.01),(D,0)])
waves([(0,at('open','beneath'),.35),span('name',.2),span('last',.25)]);wind([(0,.2),(C['alleged'],.03),(C['name'],.25),(C['hero'],.08),(C['last'],.25),(C['end'],.02),(D,0)]);scr(0,1.1,.09);[scr(C[k],.35,.045) for k in('hero','books','spread','but')]
def radar(a,b,g=.04):
    while a<b:tone(a,.5,g,880,860);creak(a+.2,.9,30,38,.25);a+=1.9
radar(.7,at('open','beneath')-.4);radar(C['name']+.2,C['hero'],.04);radar(C['hero']+.4,C['books']-.4,.02);radar(C['last']+.3,at('last','can become'),.03)
B=at('open','beneath');motor(B,2.2,.08,85);thud(B+2.1,.8,80,14);[beep(B+.8+i*.6,1100,.025,.08) for i in range(4)]
I=at('alleged','invisible');V=at('alleged','and even');noisebed(np.sign(np.sin(2*np.pi*60*T0))*.05+.05*np.sin(2*np.pi*120*T0),[(C['alleged'],I,.8)]);[tick(C['alleged']+.4+i*.31,3,2600) for i in range(4)];[thud(I+i*.17+.02,1.2,46,8) for i in range(7)];growl(I+.5,1.1,.09,38);rev(V-.1,1.4,.16);[tick(V+.2+i*.17,2.2,2200-i*110) for i in range(9)]
page(C['books']+.1,.6);scr(C['books']+.6,1.6,.15);[tick(C['spread']+.1+i*.24,2,1300+i*90) for i in range(7)];[tick(at('spread','and later')+i*.055,.8,1800) for i in range(int((C['but']-at('spread','and later'))/.055))]
thud(C['but']+.4,.7,120,16);tone(at('but','no credible')-.2,.5,.04,330,220);birds([span('real',.03)]);thud(C['real']+.75,1.1,120,16);rev(C['claims']+.3,1.2,.12);[tick(C['claims']+.3+i*.17,2,2200-i*90) for i in range(8)];thud(C['claims']+1.65,1.2,115,16)
whisper(at('last','for an')-.2,1.3,.17);[thud(at('last','can become')+.5+i*.3,.7,48,9) for i in range(3)]
done('odd')
