exec(open('src/sfx.py').read())
music(553,'dark',.52,2)
dr(open=.15,found=.05,ideas=.05,ban=.12,name=.16,books=.13,control=.13,symbols=.04,none=.08,last=.06)
fire([span('open',.45),span('found',.1),(C['books'],at('books','And books'),.5)]);crickets([span('open',.08)]);scr(0,1.1,.09);[scr(C[k],.35,.045) for k in('found','symbols')]
murmur(.8,2,.2);scr(C['found']+.1,3.4,.14);clock(C['found']+.2,C['ideas']-.2,.4,1);murmur(C['ideas']+.1,2,.2);thud(at('ideas','Ideas that')+.1,1,70,9);O=at('ideas','So they use');whisper(O+.1,1.6,.32);[scr(O+.2+i*.35,.25,.2) for i in range(3)]
B=at('ban','Within');door(C['ban']+.2,.5,1);thud(C['ban']+.35,1.1,65,9);page(B+.3,.6);thud(B+.75,1.1,110,15);[tick(B+1.2+i*.09,3,1600) for i in range(5)]
whoosh(C['name']+.3,1.8,.2);[bell(C['name']+.4+i*.13,60+[0,3,7,10,12,15,12,10,7,3][i],.03) for i in range(10)];murmur(C['books']+.1,at('books','And books')-C['books']-.1,.45);page(at('books','And books'),.6);thud(at('books','the Illuminati did'),1.1,60,8);[creak(at('control',w)-.4,.5,80,140,.4) for w in('They control gov','They control the banks','They control the music')]
[tick(C['symbols']+.2+i*.35,2.2,1700) for i in range(4)];[scr(at('symbols','secret signs')-.4+i*.22,.2,.25) for i in range(4)];scr(at('symbols','Even in')+.4,.5,.3);thud(at('none','good evidence')-.15,1.2,112,15);[crack(at('none','that the club')-.5+i*.08,.25) for i in range(5)]
rev(C['last']+1.2,.7,.1);whoosh(C['last']+1.85,.5,.2);[tone(at('last','Its story')+i*.35,.4,.03,260+i*50,280+i*55) for i in range(5)]
done('dark')
