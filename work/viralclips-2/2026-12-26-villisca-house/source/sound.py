exec(open('src/sfx.py').read())
music(541,'dark',.5,-3)
drone([(0,.15),(C['shock'],.07),(C['suspects'],.05),(C['neither'],.1),(C['visit'],.13),(C['sounds'],.25),(C['second'],.09),(C['fact'],.02),(C['unsolved'],.12),(C['enter'],.02),(C['last'],.2),(at('last','while'),.12),(C['end'],.01),(D,0)])
crickets([span('open',.12),span('visit',.12),(at('last','while'),C['end'],.06)]);wind([(0,.12),(C['shock'],.03),(C['visit'],.15),(C['sounds'],.35),(C['second'],.04),(C['last'],.25),(C['end'],.03),(D,0)])
scr(0,1.1,.09);[scr(C[k],.35,.045) for k in('shock','suspects','second','fact','enter')];murmur(C['shock']+.1,2.4,.3);bell(C['shock']+.1,55,.09);bell(C['shock']+1.4,55,.07);[page(C['suspects']+.3+i*.35,.4) for i in range(4)]
[thud(at('suspects','and one man')+.3+i*.5,.9,120,18) for i in range(2)];[thud(C['neither']+.7+i*.5,1,130,18) for i in range(2)];[crunch(C['visit']+.2+i*.4,.35) for i in range(9)]
a=C['sounds'];[creak(a+.15+i*.95,.8,38+i*6,62+i*5,.65) for i in range(4)];[thud(a+.7+i*.75,.8,54,9) for i in range(4)];nails(a+1.6,1.1,.09);breath(a+2.7,.12,1.5);whisper(at('sounds','strange')-.2,1.8,.3);bow(at('sounds','strange'),2.4,.02,392,370,5);swell(at('sounds','strange')-.3,2.2,.08);door(C['second']-.75,.45,1.2)
whisper(C['second']+1.5,1.3,.14);thud(C['fact']+1.25,1.1,120,16);thud(C['unsolved']+.95,1.2,110,15);clock(C['unsolved']+.1,C['enter']-.1,.9);birds([span('enter',.025)]);creak(C['enter']+1.3,.9,60,95,.45)
steps(C['last']+.1,8,.46,.7,70);creak(C['last']+1.2,.7,42,60,.4);W=at('last','while');[bell(W+.15+i*.2,[60,63,67,72,75,72,67,63][i],.05) for i in range(8)]
done('dark')
