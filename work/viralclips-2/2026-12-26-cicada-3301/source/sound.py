exec(open('src/sfx.py').read())
music(531,'odd',.42,-3)
drone([(0,.14),(C['cicada'],.2),(C['clues'],.12),(C['posters'],.1),(C['who'],.17),(C['more'],.1),(C['part'],.2),(C['spread'],.11),(C['recruit'],.16),(C['end'],.01),(D,0)])
hum([span('open',.14),span('invite',.14),span('signed',.14),span('nomore',.12),span('recruit',.16)],60);rainb([span('open',.16),span('posters',.4)])
scr(0,1.1,.09);keys(1.4,14,.12,.35);[beep(C['invite']+.3+i*.4,900+i*90,.03,.08) for i in range(5)];clock(C['invite']+.2,C['signed']-.2,.5);keys(C['signed']+.6,9,.13,.35)
crickets([(C['cicada'],C['cicada']+1.7,.55),(C['more'],C['never']-.3,.3),(C['recruit']+1.2,C['end']+.8,.3)],1);swell(C['cicada'],1.6,.08);gong(C['cicada']+.6,45,.14)
[(page(C['clues']+i*.7,.5),keys(C['clues']+.1+i*.7,5,.08,.3)) for i in range(4)];[beep(C['clues']+3.4+i*.14,1100+(i*137)%500,.045,.09) for i in range(10)]
steps(C['posters']+.1,5,.4,.45,95);flap(C['posters']+.5,4,.5,.2);whoosh(C['nomore']+.6,1.1,.8);bell(C['nomore']+1.7,76)
[(thud(at('who',w)-.3,1,55,8),whisper(at('who',w)-.3,.9,.13)) for w in('about','intelligence','and underground')];[thud(C['more']+.2+i*.6,.8,110,18) for i in range(3)]
page(C['never']+1,.6);swell(C['never']+1.8,1.6,.05);bow(C['part'],1.6,.018,392,370,4);[beep(C['spread']+.3+i*.2,1000+(i*171)%600,.04,.08) for i in range(9)];thud(C['spread']+3,1.4,48,7)
keys(C['recruit']+.4,8,.12,.4);[beep(C['recruit']+1.6+i*.5,700,.03,.06) for i in range(3)]
done('odd')
