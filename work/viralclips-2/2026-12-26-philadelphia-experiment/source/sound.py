exec(open('src/sfx.py').read())
music(522,'odd',.54,-1)
drone([(0,.12),(C['legend'],.05),(C['goal'],.13),(C['wrong'],.3),(C['vanish'],.12),(C['crew'],.18),(C['spread'],.04),(C['real'],.08),(C['exist'],.02),(C['end'],.01),(D,0)])
waves([span('open',.45),span('goal',.35),span('wrong',.6),span('crew',.2),span('real',.4),span('exist',.5)])
hum([(1.1,3.0,.3),span('goal',.24),span('wrong',.5),span('crew',.14)],55)
def sparks(a,b,g=.4):
    while a<b:crack(a,g*(.4+R.random()*.6));a+=.12+R.random()*.35
scr(0,1.1,.09);[scr(C[k],.35,.045) for k in('legend','spread','navy','inspire','unver')]
horn(.3,1.6,.12);sparks(1.2,2.9,.3);rev(3.0,1.0,.3)
horn(C['legend']+.4,1.8,.08,87);thud(C['legend']+3.6,.6,100,16);thud(C['legend']+5,.5,110,18)
sparks(C['goal']+.4,C['vanish']-.2,.35);swell(C['wrong'],2.4,.08);bow(C['wrong']+.3,2,.03,415,466,5)
whoosh(C['vanish']+1.7,.9,.8);bell(C['vanish']+2.6,76,.06);horn(C['vanish']+3,1.6,.08)
whisper(C['crew']+.4,3.4,.14);growl(C['crew']+1,2,.12)
page(C['spread']+.4,.5);[thud(C['spread']+1.3+i*.12,.6,110,18) for i in range(3)];noisebed(bp(nz(D+.1)[:N],800,3000)*(np.sin(2*np.pi*12*T0)>.6),[(C['spread']+2.2,C['navy']-.2,.13)])
[creak(C['navy']+.6+i*1.1,.7,34,46,.35) for i in range(3)];thud(C['navy']+3.4,1.3,70,10)
[beep(C['real']+2+i*.67,740,.04,.3) for i in range(4)];bubbles([(C['real']+1,C['inspire']-.4)],.04)
murmur(C['inspire'],2.4,.18);gull(C['exist']+.3);thud(C['unver']+1.2,1.3,70,10)
done('odd')
