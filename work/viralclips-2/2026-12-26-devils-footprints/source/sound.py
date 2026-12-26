exec(open('src/sfx.py').read())
music(562,'dark',.42,0)
drone([(0,.15),(C['marks'],.13),(C['but'],.18),(C['name'],.3),(C['people'],.24),(C['science'],.04),(C['single'],.07),(C['grown'],.12),(C['last'],.2),(C['end'],.01),(D,0)])
wind([(0,.42),(C['marks'],.3),(C['but'],.38),(C['name'],.25),(C['people'],.35),(C['science'],.08),(C['single'],.02),(C['grown'],.15),(C['last'],.42),(C['end'],.02),(D,0)])
scr(0,1.1,.09);[scr(C[k],.35,.045) for k in('science','single')];[crunch(1.6+i*.42,.45) for i in range(8)];bell(1.0,50,.09);bell(2.6,50,.07);[crunch(C['marks']+.1+i*.35,.7) for i in range(4)]
[crunch(C['but']+.4+i*.33,.4) for i in range(9)];Q=at('but','including');[crunch(Q+.4+i*.2,.5) for i in range(5)];swell(Q+.2,1.5,.07)
def bark(a,g):
    for k in(0,.33,.9):
        x=X(.16);put(fx,lp(np.sign(np.sin(2*np.pi*(330*x-600*x*x)))*.6+nz(.16)[:len(x)]*.5,1400)*np.exp(-x*16),a+k,g)
bark(C['but']+2,.04);bark(C['people']+1.2,.035);swell(C['name']+.2,2,.13);thud(at('name','as the')+.05,1.3,44,6);[thud(C['name']+.2+i*.5,.8,60,10) for i in range(5)]
[crunch(C['people']+.5+i*.75,.6) for i in range(6)];breath(C['people']+2,.07,1.3);whisper(C['people']+.6,1.3,.25);drip(at('science','changing')+.6,.14);drip(at('science','changing')+1.2,.14);murmur(at('science','and exaggerated'),2.4,.25)
[page(C['single']+.1+i*.3,.35) for i in range(4)];thud(C['single']+2.45,1,120,15);scr(at('grown','were treated'),2,.26);[crunch(C['last']+.5+i*.62,.55+i*.05) for i in range(9)];swell(at('last','had become'),2.2,.12);bow(at('last','had become')+.6,2,.018,277,262,4)
done('dark')
