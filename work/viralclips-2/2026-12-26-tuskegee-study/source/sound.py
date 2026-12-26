exec(open('src/sfx.py').read())
music(549,'sad',.5,-2)
dr(open=.02,offer=.02,told=.08,watch=.1,pen=.05,forty=.1,family=.07,news=.04,sorry=.01,last=0)
crickets([span('open',.14),span('family',.1)]);birds([span('open',.015)]);scr(0,1.1,.09);[scr(C[k],.35,.045) for k in('offer','news','last')]
[bell(.8+i*.55,[60,64,67,72,67,64][i],.05) for i in range(6)];[crunch(at('open','Government')-.1+i*.33,.3) for i in range(4)];[tick(C['offer']+.4+i*.4,2,2600) for i in range(5)];murmur(at('offer','About six'),1.6,.35)
thud(at('told','But most')+.1,1.1,90,12);page(at('told','But most')+.1,.5);breath(at('told','And nobody')+.4,.06,1.1);scr(C['watch']+.4,2,.12);clock(C['watch']+.1,C['pen']-.1,.5)
bell(C['pen']+.5,76,.05);bell(C['pen']+.75,79,.05);bell(C['pen']+1,84,.05);thud(at('pen','But the men')+.1,1.2,90,14);tick(at('pen','But the men')+.15,3,1500)
[page(C['forty']+.2+i*.145,.3) for i in range(16)];clock(C['forty']+.1,C['family']-.1,.7,.25);gong(C['family']+.2,50,.09);[bell(at('family','Some of')+.2+i*.5,[60,64,67,65,64][i],.045) for i in range(4)]
steps(C['news']+.1,3,.4,.3,90);murmur(at('news','a man')+.2,1.3,.25);page(at('news','Now the')+.05,.7);thud(at('news','Now the')+.4,.8,90,14);thud(at('news','and the study')+.06,1.3,110,14)
murmur(C['sorry']+.1,.8,.2);[bell(C['sorry']+.9+i*.4,[60,64,67,72][i],.05) for i in range(4)];page(C['last']+.4,.4);scr(at('last','to say no'),.5,.25);[bell(at('last','And you have')+.1+i*.3,[60,64,67,72][i],.05) for i in range(4)]
done('sad')
