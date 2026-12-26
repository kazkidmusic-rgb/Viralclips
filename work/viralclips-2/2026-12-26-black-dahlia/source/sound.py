exec(open('src/sfx.py').read())
music(537,'sad',.6,0)
drone([(0,.12),(C['name'],.01),(C['nick'],.06),(C['dahlia'],.15),(C['attention'],.05),(C['never'],.13),(C['books'],.05),(C['age'],.02),(C['truth'],.09),(C['last'],.03),(C['end'],0),(D,0)])
rainb([span('open',.3),span('dahlia',.3)]);motor(.5,5.5,.04,58);scr(0,1.1,.09);scr(at('name','Elizabeth')-.1,1,.18);[scr(C[k],.35,.045) for k in('nick','leads','books','age')]
typew(C['nick']+.2,8);[page(C['nick']+.9+i*.45,.5) for i in range(5)];gong(C['dahlia']+.2,53,.1);[shutter(C['attention']+x,.7) for x in(.3,.9,1.5,2.1,2.7)];murmur(C['attention']+.1,3,.22)
page(C['leads']+.3,.5);murmur(at('leads','interviewed'),1.4,.2);[thud(at('leads','and examined')+i*.2,.8,90,14) for i in range(3)];door(C['never']+.4,.35,1);[thud(C['books']+.4+i*.5,.9,120,18) for i in range(5)]
[thud(C['answer']+.1+i*.22,.5,150,22) for i in range(9)];creak(C['answer']+1,1.2,40,60,.3);[thud(C['none']+.2+i*.07,.9,110,16) for i in range(9)];fire([span('age',.14)]);[bell(C['age']+.2+i*.32,67+[0,3,7,10][i%4],.035) for i in range(7)]
wind([(C['truth'],.05),(C['truth']+2,.25),(C['last'],.03),(D,0)]);[shutter(C['last']+x,.5) for x in(.3,.8,1.4)];bell(C['last']+4.2,72);bell(C['last']+4.5,76)
done('sad')
