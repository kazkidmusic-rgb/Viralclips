exec(open('src/sfx.py').read())
music(543,'dark',.46,-5)
drone([(0,.17),(C['name'],.22),(C['accounts'],.06),(C['attic'],.24),(C['prints'],.17),(C['disputed'],.07),(C['remained'],.26),(C['suspects'],.06),(C['none'],.12),(C['today'],.03),(C['last'],.24),(C['end'],.01),(D,0)])
wind([(0,.4),(C['name'],.75),(C['accounts'],.04),(C['attic'],.3),(C['prints'],.6),(C['disputed'],.04),(C['remained'],.6),(C['suspects'],.03),(C['none'],.12),(C['today'],.1),(C['last'],.35),(C['end'],.03),(D,0)])
scr(0,1.1,.09);[scr(C[k],.35,.045) for k in('accounts','disputed','suspects')];[gong(.6+i*1.3,74,.03) for i in range(2)];creak(C['name']+.1,.9,60,100,.5);[creak(C['name']+1+i*.6,.4,70,90,.3) for i in range(2)]
scr(C['accounts']+.3,2.6,.1);clock(C['accounts']+.1,C['attic']-.4,.7);a=C['attic']
[(thud(a+.02+i*.72,1.15,50,8),creak(a+.1+i*.72,.5,40+i*5,58+i*4,.6)) for i in range(6)];breath(a+1,.12,1.2);breath(a+2.6,.15,.9);bow(a+2.8,2.3,.018,392,372,5)
[crunch(C['prints']+.1+i*.25,.7) for i in range(15)];swell(at('prints','leading')+.2,1.6,.07);[page(C['disputed']+.2+i*.5,.4) for i in range(4)]
M=at('remained','may have');gong(C['remained']+.5,69,.02);creak(M-.6,1,38,52,.6);whisper(M+.4,1.7,.3);thud(M+.3,1.3,44,6);swell(M+.2,2.3,.09);bow(M+1,2.3,.02,415,392,5)
[tick(C['suspects']+.1+i*.16,2.4,900) for i in range(8)];thud(C['none']+.62,1.2,115,16);birds([span('today',.02)]);[bell(C['today']+.3+i*.3,[60,63,67,70,67,63][i],.04) for i in range(6)]
c=at('last','the strange');[(thud(c+i*.8,.9,48,8),creak(c+.1+i*.8,.5,40,55,.45)) for i in range(4)];H=at('last','had any');breath(H+.2,.2,1.1);nails(H+1.1,1.1,.12);bow(H+1,1.6,.02,440,415,5);whisper(H+1.2,1.3,.25)
done('dark')
