exec(open('src/sfx.py').read())
music(559,'dark',.42,2)
dr(open=.08,claimed=.19,owners=.2,name=.27,passed=.1,fans=.16,then=.04,real=.05,example=.12,last=.2)
scr(0,1.1,.09);[scr(C[k],.35,.045) for k in('then','example')];murmur(.6,1.6,.2);tick(at('open','online')+.05,3.2,1200);bell(at('open','online')+.1,76,.05)
O=at('claimed','He says');creak(O,1.5,30,60,.7);whisper(O+.9,1.4,.4);swell(O+.6,1.8,.1);tick(C['owners']+.3,2,900);[tick(C['owners']+.3+i*.3,1.6,900) for i in range(4)];NM=at('owners','People get');breath(NM+.1,.09,1);whisper(NM+.3,1.2,.4);swell(NM,1.5,.09);crack(at('owners','Bad things')+.5,.7);breath(at('owners','Bad things')+.6,.07,1.2)
[creak(C['name']+.2+i*1.1,.9,28,54,.5) for i in range(2)];thud(at('name','as the Dybbuk')+.05,1.3,46,6);page(at('name','In old'),.6);whisper(at('name','In old')+.8,1.4,.3);[thud(C['passed']+.4+i*.9,.9,90-i*9,14) for i in range(4)]
crowdQ=C['fans'];murmur(crowdQ+.2,2.6,.25);whisper(at('fans','And a museum')+.8,1.2,.3);murmur(C['then']+.2,1.6,.18);thud(at('then','He made')+.1,1.2,112,15);rev(C['real']+.1,1.2,.14);tick(C['real']+1.35,2.4,700);thud(C['real']+1.3,.7,150,22)
swell(at('example','can change'),1.6,.1);whisper(at('example','can change')+.3,1.4,.35);creak(at('last','But would')+.4,1.8,26,48,.7);breath(at('last','But would')+.6,.07,1.2)
done('dark')
