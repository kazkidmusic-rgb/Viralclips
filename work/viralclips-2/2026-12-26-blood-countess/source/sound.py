exec(open('src/sfx.py').read())
music(544,'dark',.5,-4)
drone([(0,.12),(C['name'],.18),(C['legend'],.12),(C['killers'],.2),(C['accused'],.09),(C['doubt'],.05),(C['long'],.05),(C['detail'],.13),(C['enough'],.08),(C['last'],.13),(C['end'],.01),(D,0)])
wind([(0,.45),(C['name'],.12),(C['legend'],.05),(C['killers'],.15),(C['accused'],.03),(C['detail'],.15),(C['end'],.03),(D,0)]);fire([(C['name'],C['accused'],.12),span('enough',.12)])
scr(0,1.1,.09);[scr(C[k],.35,.045) for k in('legend','doubt','long','last')];[gong(.5+i*2.2,50,.09) for i in range(3)]
def raven(a):
    for k in(0,.33):
        x=X(.24);put(fx,bp(nz(.24),500,1900)[:len(x)]*(.5+.5*np.sign(np.sin(2*np.pi*95*x)))*fade(len(x),.02,.12),a+k,.22)
raven(1.7);raven(4.3);raven(C['detail']+.2)
def choir(a,d,m,g):
    x=X(d)
    for q in(0,3,7,12):put(fx,np.sin(2*np.pi*hz(m+q)*x+.02*np.sin(2*np.pi*4.6*x)*30)*np.sin(np.linspace(0,np.pi,len(x))),a,g/(1+q*.12))
choir(C['name']+.2,3.2,50,.03);choir(C['killers']+.4,3.6,47,.035);choir(C['last']+.1,4,48,.03)
scr(C['legend']+.5,2.6,.12);page(C['legend']+.1,.5);bow(C['killers']+2,2,.013,349,330,4);swell(C['killers']+1,2.4,.06);[thud(at('accused','and several')+.7,1.1,120,16)];murmur(C['accused']+.2,3,.25)
[scr(C['doubt']+1.1+i*.5,.25,.2) for i in range(3)];[thud(at('doubt','and the political')+.4+i*.6,.8,140,20) for i in range(3)];[tick(C['long']+.6+i*.11,2,900+i*30) for i in range(20)];bell(C['long']+2.8,67,.06)
[crack(C['detail']+.8+i*.4,.35) for i in range(4)];[bell(C['enough']+.3+i*.4,[60,63,67,63,60][i],.045) for i in range(5)];crack(at('last','lacks')-.1,.7);[tick(at('last','lacks')+.4+i*.12,2,1500+i*200) for i in range(8)]
done('dark')
