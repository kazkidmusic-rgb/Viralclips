exec(open('src/sfx.py').read())
music(531,'odd',.45,0)
drone([(0,.12),(C['signed'],.16),(C['duck'],.05),(C['phone'],.12),(C['map'],.06),(C['poster'],.1),(C['door'],.15),(C['inside'],.09),(C['more'],.08),(C['who'],.15),(C['last'],.17),(C['end'],.01),(D,0)])
hum([span('open',.1),span('msg',.12),span('signed',.12),span('inside',.12),span('last',.1)],60);rainb([(at('poster','hung'),C['door'],.35)])
scr(0,1.1,.09);[scr(C[k],.35,.045) for k in('map','more')];bell(C['open']+2.1,79);keys(C['msg']+.3,22,.13,.35);tick(at('msg','Find')+.1,3,900);swell(at('signed','3301')-.2,1.4,.07);thud(at('signed','3301')+.05,1.2,70,9)
keys(C['duck']+.3,6,.2,.35);page(at('duck','only found'),.6)
def quack(a0,g):
    x=X(.2);f=430-500*x;p=2*np.pi*np.cumsum(f)/sr;y=bp(np.sign(np.sin(p)),500,2400)*np.sin(np.linspace(0,np.pi,len(x)))**.6;put(fx,y,a0,g)
quack(at('duck','a picture')+.1,.05);quack(at('duck','a picture')+.4,.04);thud(at('duck','It looked')+.15,1.1,112,15);bell(at('duck','was hiding')+.05,81)
[beep(C['phone']+.4+i*.16,[941,697,770,852,697,941][i],.03,.1) for i in range(6)];static(at('phone','and a recorded'),.35,.07);murmur(at('phone','and a recorded')+.3,1.8,.22)
[thud(C['map']+.95+i*.2,.6,160,22) for i in range(8)];steps(C['poster']+.1,5,.4,.4,95);flap(at('poster','hung'),4,.4,.2);[beep(at('poster','and a new')+.7+i*.12,1500,.04,.08) for i in range(2)]
crickets([(at('poster','hung'),C['door']-.2,.3),(C['last'],C['end'],.3)],1)
steps(at('door','Only the')+.2,8,.2,.4,110);door(at('door','Then it')+.3);thud(at('door','Then it')+.32,1.5,60,9);keys(C['inside']+.4,20,.13,.3);tick(at('inside','Then that')+.9,3.2,800);[thud(C['more']+.1+i*.5,.8,120,18) for i in range(3)]
page(at('more','The last')+.05,.7);[thud(at('who',w),1,58,8) for w in('Was it','a spy','or hackers')];thud(at('who','Nobody')+.05,1.2,112,15);swell(at('last','And what')-.3,1.6,.07);bow(at('last','And what'),1.8,.016,392,370,4)
done('odd')
