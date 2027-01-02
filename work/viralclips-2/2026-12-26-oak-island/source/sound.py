exec(open('src/sfx.py').read())
music(534,'odd',.48,2)
drone([(0,.06),(C['target'],.1),(C['legend'],.12),(C['pirates'],.01),(C['money'],.04),(C['problem'],.13),(C['holes'],.1),(C['last'],.12),(C['end'],.01),(D,0)])
waves([span('open',.4),span('pirates',.3)]);[gull(x) for x in(.5,3.6,C['pirates']+.4)];scr(0,1.1,.09);[scr(C[k],.35,.045) for k in('docs','objects','holes')]
[creak(.8+i*1.2,.8,50,64,.2) for i in range(4)]
def digs(a,b,dt=.75):
    while a<b:[(crunch(a,.7),scr(a,.18,.25),thud(a+.38,.5,110,18))];a+=dt
wind([span('target',.25),span('holes',.1)]);drip(C['target']+1.2);drip(C['target']+2.4)
digs(C['legend']+.1,C['legend']+1.7,.5);[drip(C['legend']+2+i*.6) for i in range(6)];bubbles([(C['legend']+3.7,C['pirates']-.3)],.06)
creak(C['pirates']+.6,.8,40,70,.4);[bell(C['pirates']+1+i*.1,84+i*3,.05) for i in range(4)];page(C['docs']+.4,.7);bell(C['docs']+1.8,79)
digs(C['money']+.1,at('money','digging'));motor(at('money','digging'),C['objects']-at('money','digging')-.1,.12,58);[page(C['money']+.5+i*.5,.25) for i in range(4)]
[thud(C['objects']+.3+i*.4,.7,190,28) for i in range(3)];scr(at('objects','confirmed'),.6,.3);bow(C['problem'],1.4,.016,370,349,4)
digs(C['holes']+.2,C['last']-1.5,.6);creak(C['holes']+2.4,1,30,44,.3)
digs(C['last']+.2,at('last','or the traces')-.4,.8);knock(at('last','or the traces'),2,.9,.3);bell(at('last','or the traces')+.6,72)
done('odd')
