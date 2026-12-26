exec(open('src/sfx.py').read())
music(552,'dark',.5,0)
drone([(0,.13),(C['theories'],.1),(C['owl'],.2),(C['footage'],.12),(C['real'],.01),(C['claims'],.13),(C['theatre'],.02),(C['combo'],.06),(C['last'],.12),(at('last','without'),.03),(C['end'],.01),(D,0)])
crickets([span('open',.12),span('name',.1),span('owl',.08),(C['footage'],at('footage','spread online'),.12)]);scr(0,1.1,.09);[scr(C[k],.35,.045) for k in('theories','combo')]
def hoot(a,g=.09):
    for k,d in((0,.28),(.42,.16),(.62,.6)):
        x=X(d);put(fx,(np.sin(2*np.pi*(330-20*x/d)*x)+.25*np.sin(2*np.pi*(660-40*x/d)*x))*np.sin(np.linspace(0,np.pi,len(x))),a+k,g)
hoot(1.4);hoot(C['name']+.6);hoot(at('owl','owl statue'),.12);hoot(C['last']+.3,.07);fire([span('name',.25),span('owl',.4),(C['footage'],at('footage','spread online'),.3)])
[crunch(.9+i*.4,.3) for i in range(9)];a=C['owl']+.2
while a<at('footage','spread online'):thud(a,.85,50,7);a+=.95
swell(at('owl','owl statue')-.5,1.8,.07);murmur(C['theories']+.2,2.4,.25);[tick(C['theories']+.4+i*.45,2,1300) for i in range(4)];static(C['footage']-.05,.35,.1);[tick(at('footage','spread online')+i*.18,2.4,1700+i*100) for i in range(7)]
birds([span('real',.03)]);murmur(C['real']+.1,1.8,.2);thud(C['real']+.85,1.1,120,16);thud(C['claims']+1.65,1.2,112,15);applause(C['theatre']+1.9,2.3,.2);[thud(C['combo']+.9+i*.7,.7,130,18) for i in range(3)];bell(at('combo','makes')+.3,74,.05);bow(C['last']+.4,2,.012,349,330,4);applause(at('last','without')+.5,1.8,.14)
done('dark')
