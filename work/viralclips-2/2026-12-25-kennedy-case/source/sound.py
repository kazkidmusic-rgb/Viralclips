exec(open('src/sfx.py').read())
# music: slow and serious, written for this video. No gunshots, no jump scare, on purpose.
mel=[(0,60),(3,63),(4,67),(8,65),(11,63),(12,60),(16,58),(19,60),(20,63),(24,62),(32,60),(35,65),(36,68),(40,67),(43,63),(44,62),(48,60)]
Cm,Ab,Fm,G7=(48,55,60,63),(44,51,56,60),(41,53,56,60),(43,50,55,59)
har=[(0,Cm,8),(8,Ab,8),(16,G7,8),(24,Cm,8),(32,Fm,8),(40,G7,8),(48,Cm,8)]
end=C['end'];tune(mel,har,.5,56,end-.2)
drone([(0,.03),(4.2,.1),(C['clock'],.1),(C['tv'],.06),(C['name'],.1),(C['warren'],.05),(C['millions'],.05),(C['second'],.14),(C['power'],.13),(C['years'],.05),(C['sound'],.04),(C['noplot'],.08),(C['decades'],.07),(C['ask'],.06),(end,.01),(D,0)])
def murmur(a,d,g,fo=.3):n=int(d*sr);y=nz(d)[:n];put(fx,bp(y,220,950)*(.55+.45*np.sin(2*np.pi*3.7*X(d))*np.sin(2*np.pi*1.3*X(d)+1))*fade(n,.2,fo),a,g)
def static(at,d,g):n=int(d*sr);y=nz(d)[:n]*(np.repeat(R.random(n//600+1),600)[:n]>.35);put(fx,bp(y,900,6000)*fade(n,.005,.05),at,g)
def page(at,g=.3):n=int(.5*sr);put(fx,bp(nz(.5),700,5200)[:n]*np.sin(np.linspace(0,np.pi,n))**1.5*(1+.6*np.sin(2*np.pi*19*X(.5))),at,g)
def stamp(at,g=1):thud(at,g,84,13);tick(at,g,750)
def typew(a,n,g=.9):
    x=a
    for i in range(n):tick(x,g,1500+R.random()*500);thud(x,.12*g,220,30);x+=.09+R.random()*.09
scr(0,1.1,.09)
for k in('clock','tv','name','warren','years','probably','sound','noplot','decades','ask'):scr(C[k],.35,.045)
# the crowd goes quiet
murmur(.1,4.6,.24,1.2);wind([(0,0),(4.0,.02),(5,.15),(C['clock']-.2,.15),(C['clock'],0),(D,0)]);creak(4.1,1.2,20,27,.2)
x=C['clock']+.1;i=0
while x<C['tv']-.1:tick(x,1.5,1200 if i%2 else 850);x+=.25 if x<C['clock']+2.6 else .5;i+=1
murmur(C['tv']+.2,2.8,.13,.05);[tick(C['tv']+.5+i*.55,.7,2400) for i in range(5)];static(C['tv']+3.05,2.4,.12)
typew(C['name']+.5,11);thud(C['name']+.05,.3,120,20)
thud(C['warren']+.2,1.2,64,9);page(C['warren']+.9);stamp(C['warren']+2.95,1.4)
murmur(C['millions']+.1,2.9,.22);[tick(C['millions']+.3+i*.16,.4,1000) for i in range(11)]
beat(C['second']+.2,.5);beat(C['second']+1.2,.6);bow(C['second']+.7,1.5,.022,370,349,4)
whisper(C['power']+.1,2.6,.1);[tick(C['power']+1.7+i*.09,.6,1700) for i in range(13)];thud(C['power']+3.0,.6,60,9)
[page(C['years']+.2+i*.27,.28) for i in range(7)];stamp(C['years']+2.55,.8)
thud(C['probably']+.2,1.2,64,9);page(C['probably']+.9);stamp(C['probably']+2.75,1.4)
def tape(a,d,g):n=int(d*sr);x=X(d);put(fx,(bp(nz(d),900,5000)[:n]*.6+.25*np.sin(2*np.pi*(118+2*np.sin(2*np.pi*.8*x))*x))*fade(n,.05,.05),a,g)
tick(C['sound']+.1,1.5,700);tape(C['sound']+.15,4.6,.05);murmur(C['sound']+.3,2.1,.1,.1);stamp(C['sound']+3.25,1.2)
[scr(C['noplot']+.3+i*.2,.25,.12) for i in range(5)];stamp(C['noplot']+1.8,1.3)
steps(C['decades']+.1,10,.55,.3,75);thud(C['decades']+1.8,.35,130,20);[creak(C['decades']+2.4+i*1.9,.8,24,32,.14) for i in range(2)]
tick(C['ask']+.4,.9,900);tick(C['ask']+1.6,.8,1100);bow(C['ask']+1.6,2.4,.013,466,440,3)
mix(None,end,(60,63,67,72,75))
