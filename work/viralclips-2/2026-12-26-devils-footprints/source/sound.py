exec(open('src/sfx.py').read())
music(562,'dark',.42,0)
dr(open=.13,marks=.12,but=.18,name=.3,people=.24,science=.04,single=.07,grown=.12,last=.22)
wind([(0,.42),(C['marks'],.2),(C['but'],.38),(C['name'],.25),(C['people'],.35),(C['science'],.08),(C['single'],.02),(C['grown'],.15),(C['last'],.42),(C['end'],.02),(D,0)])
scr(0,1.1,.09);[scr(C[k],.35,.045) for k in('science','single')];bell(1.0,50,.09);creak(at('open','people open')+.1,1,34,60,.6);creak(at('open','people open')+.45,.9,40,64,.4);[crunch(C['marks']+.1+i*.35,.6) for i in range(4)];rev(C['marks'],1,.1)
[crunch(C['but']+.4+i*.33,.4) for i in range(9)];Q=at('but','it stops');[crunch(Q+.4+i*.2,.5) for i in range(5)];swell(Q+.2,1.5,.07)
def bark(a,g):
    for k in(0,.33,.9):
        x=X(.16);put(fx,lp(np.sign(np.sin(2*np.pi*(330*x-600*x*x)))*.6+nz(.16)[:len(x)]*.5,1400)*np.exp(-x*16),a+k,g)
bark(C['but']+2,.04);bark(C['people']+1.2,.035);W=at('name','Some people');whisper(W,1.2,.4);swell(W-.2,2,.13);thud(at('name','the Devil')+.05,1.3,44,6);bow(at('name','the Devil')+.1,1.6,.02,277,262,5)
[crunch(C['people']+.5+i*.7,.6) for i in range(4)];breath(C['people']+1.2,.07,1.3);page(at('people','The newspapers')+.1,.7);[thud(at('science','Maybe donkeys')+.1+i*.3,.6,150,24) for i in range(4)];[crunch(at('science','Maybe mice')+.2+i*1.1,.3) for i in range(2)]
[drip(at('science','And melting')+.3+i*.55,.14) for i in range(4)];[page(C['single']+.1+i*.3,.35) for i in range(4)];scr(at('grown','and people made'),2,.26);[crunch(C['last']+.3+i*.62,.55+i*.05) for i in range(7)];swell(at('last','And one very'),2.2,.12);bow(at('last','And one very')+.6,2,.018,277,262,4)
done('dark')
