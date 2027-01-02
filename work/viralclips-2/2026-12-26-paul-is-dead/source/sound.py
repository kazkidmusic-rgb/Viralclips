exec(open('src/sfx.py').read())
music(524,'warm',.46,2)
drone([(0,.02),(C['impostor'],.08),(C['clue'],.12),(C['back'],.09),(C['news'],.01),(C['strange'],.13),(C['joked'],0),(C['end'],0),(D,0)])
scr(0,1.1,.09);[scr(C[k],.35,.045) for k in('impostor','hiding','clue','news','joked','cover')]
murmur(.6,4,.2);[whisper(1.6+i*.35,1,.09) for i in range(4)]
def strum(at,ns,g=.07,rv=0):
    for i,m in enumerate(ns):
        x=X(1.1);f=hz(m);y=sum(np.sin(2*np.pi*f*k*x)/k**1.3 for k in range(1,7))*np.exp(-3*x);put(fx,(y[::-1] if rv else y),at+i*.035,g)
strum(C['impostor']+.3,(40,47,52,56,59,64));strum(C['impostor']+1.4,(45,52,57,60,64));applause(C['impostor']+.2,2.6,.12);bow(C['impostor']+1.8,1.6,.016,415,392,4)
bell(C['hiding']+1.3,79);whoosh(C['hiding']+.3,.9,.3)
steps(C['road']+.1,8,.42,.35,95);motor(C['road']+.1,2.6,.04,58);bell(C['road']+1.9,83)
gong(C['clue']+.3,55,.13);gong(C['clue']+2,55,.1)
nails(C['back']+.1,.5,.12);[strum(C['back']+.8+i*.75,n,.075,1) for i,n in enumerate([(52,56,59,64),(50,54,57,62),(45,49,52,57),(52,55,59,64)])];static(C['back']+.4,3.4,.03)
typew(C['news']+.1,9);page(C['news']+1.3,.4);static(C['news']+2.2,.5,.12);[bell(C['news']+2.7+i*.12,72+i*4,.05) for i in range(4)];murmur(C['news']+3,2.4,.18)
wind(gate([span('farm',.24)]));[tone(C['farm']+x,.5,.03,310,280,.09) for x in(.5,1.2,3.6)];steps(C['farm']+.1,6,.36,.25);shutter(C['farm']+2.55,.8);bell(C['farm']+2.9,84,.07)
creak(C['collapse']+.2,1,60,120,.25);crack(C['collapse']+1.28,1.8);thud(C['collapse']+1.3,1.4,110,16)
swell(C['strange']+.1,1.8,.06);murmur(C['joked'],2,.16);[tone(C['joked']+.3+i*.2,.16,.035,420+i*50,300+i*50) for i in range(6)]
steps(C['cover']+.2,6,.4,.25,95);[thud(C['cover']+1.5+i*.35,.5,240,30) for i in range(2)]
strum(C['title']+.9,(48,52,55,60,64,67),.09);bell(C['title']+1,84,.05)
done('warm')
