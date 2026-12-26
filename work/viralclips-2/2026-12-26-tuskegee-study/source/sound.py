exec(open('src/sfx.py').read())
music(549,'sad',.5,-2)
drone([(0,.02),(C['exam'],.06),(C['told'],.08),(C['pen'],.05),(at('pen','men with'),.13),(C['forty'],.1),(C['news'],.03),(C['family'],.01),(C['abuse'],.11),(C['how'],.12),(C['last'],0),(D,0)])
crickets([span('open',.14),span('family',.1)]);birds([span('open',.015)]);scr(0,1.1,.09);[scr(C[k],.35,.045) for k in('exam','news','last')]
[bell(.8+i*.55,[60,64,67,72,67,64][i],.05) for i in range(6)];[crunch(1.4+i*.42,.18) for i in range(9)];scr(C['exam']+.4,2.2,.12);clock(C['exam']+.1,C['told']-.1,.5);breath(at('told','about what')-.2,.05,1.1)
bell(C['pen']+.5,76,.05);bell(C['pen']+.75,79,.05);bell(C['pen']+1,84,.05);thud(at('pen','men with')+.1,1.2,90,14);tick(at('pen','men with')+.15,3,1500)
[page(C['forty']+.2+i*.145,.3) for i in range(18)];clock(C['forty']+.1,C['news']-.1,.7,.25);page(C['news']+.05,.7);thud(C['news']+.4,.8,90,14);[bell(C['family']+.2+i*.5,[60,64,67,72,71,67,64][i],.045) for i in range(7)]
crack(C['abuse']+.9,.6);thud(C['abuse']+.95,1,60,9);clock(C['how']+.3,C['last']-.2,.5,1);[scr(C['last']+1+i,.3,.22) for i in range(3)];scr(at('last','and independent'),1.2,.2);[bell(at('last','matter')+.1+i*.3,[60,64,67,72][i],.05) for i in range(4)]
done('sad')
