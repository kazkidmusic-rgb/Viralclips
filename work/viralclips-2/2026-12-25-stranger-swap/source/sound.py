exec(open('src/sfx.py').read())
# music: a calm street tune that slowly turns uneasy, written for this video; no jump scare, on purpose
mel=[(0,65),(2,69),(4,72),(6,70),(8,69),(12,65),(16,67),(18,70),(20,74),(24,72),(32,65),(34,68),(36,72),(40,70),(42,68),(44,67),(48,65)]
F0,C0,Bb,Db=(53,60,65,69),(48,55,60,64),(46,53,58,62),(49,56,61,65)
har=[(0,F0,8),(8,C0,8),(16,Bb,8),(24,F0,8),(32,Db,8),(40,C0,8),(48,F0,8)]
end=C['end'];tune(mel,har,.48,56,end-.2)
drone([(0,.02),(C['replaced']+2,.02),(C['replaced']+2.8,.12),(C['notice'],.05),(C['real'],.02),(C['block'],.05),(C['swap'],.1),(C['cont'],.03),(C['wrong'],.15),(C['never'],.05),(C['term'],.03),(C['blink'],.05),(C['question'],.13),(C['much'],.13),(end,.01),(D,0)])
# the street: soft air and birds
wind([(0,.09),(C['notice']-.05,.09),(C['notice'],0),(C['asks']-.05,0),(C['asks'],.09),(C['swap']-.05,.09),(C['swap'],.02),(C['cont'],.08),(C['wrong']-.05,.05),(C['wrong'],.02),(C['never'],0),(C['question']-.05,0),(C['question'],.12),(end-.1,.1),(end,0),(D,0)])
def bird(at,g):
    for j in range(R.integers(2,5)):
        d=.09;n=int(d*sr);f=np.linspace(3000+700*R.random(),3900+700*R.random(),n);put(fx,np.sin(2*np.pi*np.cumsum(f)/sr)*fade(n,.02,.05),at+j*.13,g)
for a,b in((0,C['replaced']+2),(C['asks'],C['door']+2),(C['cont']+1.4,C['wrong'])):
    x=a+.4
    while x<b:bird(x,.05);x+=1.1+R.random()*.9
scr(0,1.1,.09)
for k in('notice','real','asks','cont','wrong','never','differ','term','blink','question','much'):scr(C[k],.35,.045)
def pop(at):thud(at,.4,150,26);tick(at,.5,1000)
pop(.5);rev(C['replaced']+2.75,1.1,.3);whoosh(C['replaced']+2.35,.8,.45);thud(C['replaced']+2.75,.9,60,8)
[pop(C['notice']+x) for x in(.45,.7)];bow(C['notice']+.7,1.0,.014,480,470,3)
[scr(C['real']+x,.3,.16) for x in(.6,.9,1.3,1.7,2.2)]
steps(C['asks']+.1,6,.28,.28,95);pop(C['asks']+2.3)
steps(C['door']+1.5,11,.3,.34,80);steps(C['block'],8,.33,.4,80);[creak(C['door']+1.9+i*.95,.6,38,55,.2) for i in range(3)];[creak(C['block']+.2+i*1.1,.6,42,60,.24) for i in range(2)]
whoosh(C['block']+.1,1.1,.22);thud(C['block']+.5,.6,55,7)
steps(C['swap']+.6,8,.27,.3,92);whoosh(C['swap']+1.5,.8,.3);pop(C['swap']+.1);breath(C['swap']+2.9,.2,.9);bow(C['swap']+1.2,2.6,.016,410,430,3);beat(C['swap']+3.6,.5)
steps(C['cont'],5,.3,.26,80);whoosh(C['cont']+.1,1.0,.2)
thud(C['wrong']+.1,1.0,48,5);bow(C['wrong']+.3,1.7,.024,370,392,4)
pop(C['never']+.2);thud(C['never']+1.6,.4,90,14);thud(C['never']+2.6,.8,62,9)
[scr(C['differ']+x,.25,.12) for x in(.1,.5)]
for a,f in((C['differ']+1.1,150),(C['differ']+1.9,105)):
    n=int(.6*sr);put(fx,lp(((np.cumsum(f*(1+.1*np.sin(2*np.pi*3*X(.6))))/sr)%1)*2-1,700)[:n]*(.5+.5*np.sin(2*np.pi*6*X(.6)))*fade(n,.05,.1),a,.12)
whoosh(C['term']+.95,.4,.25);thud(C['term']+1.15,.5,70,10)
[tick(C['blink']+.2+i*.5,.45,1800+300*(i%2)) for i in range(9)];whoosh(C['blink']+2.1,.3,.4);thud(C['blink']+2.3,.8,58,8);bow(C['blink']+2.6,1.9,.014,530,515,3)
steps(C['question']+.1,7,.4,.24,88);k=.75
while k<end-C['much']:whoosh(C['much']+k-.1,.22,.3);tick(C['much']+k,.7,700);k+=.75
beat(end-.9,.5);creak(end+.2,.7,45,70,.12)
mix(None,end,(65,69,72,77,81))
