exec(open('src/sfx.py').read())
music(532,'dark',.5,1)
drone([(0,.02),(C['trees'],.14),(C['witness'],.04),(C['visit'],.1),(C['problem'],.18),(C['crater'],.05),(C['stories'],.16),(C['burst'],.08),(C['size'],.04),(C['mark'],.09),(C['end'],.01),(D,0)])
birds([(.2,2.6)],.04);noisebed(lp(nz(D+.1)[:N],500)*1.6,[(1.0,C['trees'],.55),(C['witness']+.2,C['visit']-.2,.22),(C['burst']+.6,C['burst']+3.5,.4)])
boom(C['trees']-.15,1.1);[crack(C['trees']+.1+i*.13,.5+R.random()*.4) for i in range(9)];[creak(C['trees']+.3+i*.4,.7,60,24,.4) for i in range(3)];wind([(C['trees'],.3),(C['trees']+1,.6),(C['witness'],.1),(C['visit'],.35),(C['problem'],.3),(C['crater'],.3),(C['stories'],.1),(C['burst'],.08),(C['size'],.05),(C['mark'],.35),(C['end'],.05),(D,0)])
scr(0,1.1,.09);[scr(C[k],.35,.045) for k in('witness','size')];steps(C['visit']+.2,10,.42,.35);bow(C['problem'],1.5,.016,370,349,4);scr(C['crater']+.5,.8,.15)
tone(C['stories']+.2,2.6,.035,420,560,.06);hum([(C['stories']+3.1,C['burst']-.1,.35)],70);[crack(C['stories']+3.2+i*.3,.4) for i in range(5)]
boom(C['burst']+3.4,.55);[whoosh(C['energy']+.2+i*1.1,.9,.6) for i in range(3)];[crack(C['energy']+.9+i*.12,.5) for i in range(5)];[thud(C['size']+.25+i*.5,.8+i*.3,90-i*18,12) for i in range(3)];scr(C['mark']+3,1,.18)
done('dark')
