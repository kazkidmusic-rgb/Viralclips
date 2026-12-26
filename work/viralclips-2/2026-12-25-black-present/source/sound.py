exec(open('src/sfx.py').read())
# music: "God Rest Ye Merry, Gentlemen" (traditional, 18th century or older) on a slow music box
E1=[(0,64),(1,64),(2,71),(3,71),(4,69),(5,67),(6,66),(7,64),(8,62),(9,64),(10,66),(11,67),(12,69),(13,71)]
mel=E1+[(b+16,m) for b,m in E1]+[(32,71),(33,72),(34,69),(35,71),(36,72),(37,74),(38,76),(39,71),(40,69),(41,67),(42,64),(43,66),(44,67),(45,69),(47,67),(48,69),(49,71),(51,72),(52,71),(53,71),(54,69),(55,67),(56,66),(57,64)]
Em,Am,B7,G=(40,52,59,64),(45,52,57,60),(47,54,59,63),(43,55,59,62)
har=[(1,Em,4),(5,Em,4),(9,Am,4),(13,B7,4),(17,Em,4),(21,Em,4),(25,Am,4),(29,B7,4),(33,Am,4),(37,G,4),(41,Em,4),(45,Am,4),(49,Em,4),(53,B7,4),(57,Em,4)]
end=C['end'];h=A(18)+1.62;eye=Z(21)+.75
tune(mel,har,.82,62,end-.3,quiet=((A(3)+1.2,A(5)),(C['inside']+.6,C['run']),(C['hand'],C['morning'])))
drone([(0,.02),(C['reach'],.05),(C['warnbox'],.15),(C['inside'],.18),(C['run'],.08),(C['call'],.16),(C['bigger'],.18),(C['scratch'],.2),(C['photo'],.1),(C['faces'],.16),(C['figure'],.24),(C['drop'],.16),(h,.3),(C['morning']-.1,.2),(C['morning'],.02),(C['black2'],.05),(C['breathe'],.18),(eye,.24),(end,.03)])
scr(0,1.1,.09);steps(1.1,5,.32,.1);tick(3.0,.1,1200)
for k in('paper','parents','reach','froze','bed','call','photo','morning','black2'):scr(C[k],.35,.045)
whisper(A(3)+1.3,1.5,.12);whisper(A(4)-.15,2.0,.2);breath(A(4)+.1,.2,1.6)
beat(C['froze']+.1,.45);beat(C['froze']+.8,.45);bow(C['froze'],1.3,.02,1300,1380,3)
creak(C['inside']+.7,1.1,30,55,.3);growl(C['inside']+1.5,1.2,.4,40);breath(C['inside']+1.7,.25,1.0)
steps(C['run'],8,.2,.32,95);breath(C['run']+.3,.2,.5);breath(C['run']+1.1,.2,.5);creak(C['bed']-.05,.6,40,70,.2)
bow(C['bed']+.3,1.4,.03,520,500,3)
whisper(A(9)-.2,2.9,.16);bow(A(9)-.2,2.8,.022,880,840,4);[crack(A(9)+.05+j*.22,.12) for j in range(4)];growl(Z(9)-.1,.8,.35,36)
steps(C['walk']+.2,4,.62,.26);[creak(C['walk']+.5+j*1.25,.5,34,50,.14) for j in range(2)]
for d in(.45,.95):thud(A(11)+d,1.0,46,6);creak(A(11)+d,.4,24,40,.25)
growl(A(11)+1.2,.7,.4,38)
for j in range(8):nails(A(12)-.25+j*.29,.24,.12)
nails(Z(12)+.1,.65,.16);thud(Z(12)+.35,.5,60)
whoosh(A(13)+.6,.7,.22);swell(A(13)+.4,2.0,.05);creak(A(13)+1.3,.7,26,44,.28)
whoosh(A(14)-.1,.5,.12);bow(C['faces'],2.0,.045,740,700,5);thud(C['faces'],.7,44,5);whisper(C['faces'],1.8,.1)
k=C['faces']
while k<C['drop']:beat(k,.3);k+=.8
growl(C['figure']+.3,2.6,.4,34);swell(C['figure']+.5,2.4,.05);rev(A(16)+2.1,1,.25);thud(A(16)+2.1,.9,40,5);bow(A(16)+2.1,1.1,.05,980,1040,5)
whoosh(A(17)+.3,.7,.14);tick(A(17)+1.05,.4,900);breath(A(17),.3,.6)
creak(C['hand'],1.3,22,46,.32);[crack(C['hand']+.3+j*.27,.22) for j in range(5)];growl(C['hand']+.2,1.4,.5,42)
scare(h);nails(h+.5,.8,.12);whoosh(C['morning']-1.0,.9,.25);thud(C['morning']-.25,1.3,38,5)
steps(C['morning']+.5,4,.33,.1);bow(C['black2'],2,.018,620,600,3)
for j in range(3):breath(A(21)-.35+j*1.95,.42+.08*j,1.0);breath(A(21)+.6+j*1.95,.28+.06*j,.95)
creak(eye-.2,.8,24,50,.35);bow(eye,1.8,.07,820,1000,6);growl(eye,1.6,.5,38);whisper(eye+.1,2.0,.22);thud(eye,1.0,42,5)
mix(h,end,(52,64,67,71,76))
