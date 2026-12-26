exec(open('src/sfx.py').read())
music(539,'odd',.55,1)
drone([(0,.13),(C['tool'],.05),(C['tree'],.01),(C['dna'],.04),(C['arrest'],.12),(C['cold'],.03),(C['privacy'],.1),(C['you'],.08),(C['last'],.03),(C['end'],.01),(D,0)])
scr(0,1.1,.09);[scr(C[k],.35,.045) for k in('serious','tool','dna','arrest','cold','you')];creak(.7,.7,60,90,.4);[page(1.2+i*.5,.35) for i in range(5)];clock(.4,C['serious']-.1,.6);crickets([span('serious',.05)]);siren(C['serious']+.3,3.4,.03)
[tick(C['serious']+.1+i*.5,1.5,900) for i in range(6)];rev(C['tool']+1.2,1,.06);[bell(at('tool','to an')+.2+i*.12,67+[0,4,7,12][i],.05) for i in range(4)]
creak(C['tree']-.2,1.5,90,170,.5);[tick(C['tree']+.1+i*.1,1.2,700+i*60) for i in range(13)]
[beep(C['dna']+.3+i*.55,1250 if i%2 else 940,.04,.09) for i in range(4)];[beep(at('dna','helped')+.3+i*.35,1500,.05,.14) for i in range(3)]
[tick(C['branches']+.7+i*.27,1.6,500+i*30) for i in range(13)];swell(at('branches','investigators identified')-.1,2,.06);thud(at('branches','investigators identified')+.3,1,70,10)
knock(C['arrest']+.2,3,1.1,.32);door(C['arrest']+1.15,.3,.8);[thud(at('arrest','and later')+.4+i*.28,1,170,24) for i in range(2)]
[(creak(C['cold']+.7+i*.4,.25,90,140,.25),bell(C['cold']+.8+i*.4,72+[0,2,4,7,9,12][i],.045)) for i in range(6)];thud(C['privacy']+1,1.1,130,12);tick(C['privacy']+1.05,3,1600);clock(C['privacy']+1.4,C['you']-.1,.6)
scr(C['you']+.8,.3,.25);scr(C['you']+1.1,.3,.25);scr(at('you','could still'),1.2,.16);bow(at('you','through a')-.2,2,.012,349,330,4);creak(C['last']+.2,1,90,150,.25);[bell(at('last','was hidden')+.2+i*.42,[60,64,67,72][i],.06) for i in range(4)]
done('odd')
