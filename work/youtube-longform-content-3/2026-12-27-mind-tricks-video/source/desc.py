import json,re,textwrap
import math,run
st=lambda n:math.ceil(OFF+run.T0[run.NAME.index(n)]+.6)          # first whole second in which the page turn is over
OFF=3.25;J=json.load(open('vo.json'));end=lambda i:J[i]['end']
C=[(10,7,'Two voices at once'),(9,19,'Which circle is bigger?'),(8,34,'Which gray is lighter?'),(7,45,'Where is the flash?'),(6,54,'The rubber hand'),(5,65,'What do you hear?'),(4,75,'Say the color'),(3,88,'What did you see?'),(2,97,'Two people talking'),(1,107,'Count the passes')]
f=lambda t:'%d:%02d'%(int(t)//60,int(t)%60)
PH=json.load(open('photos/cards.json'))['cards'];X=json.load(open('chosen.json'))
d="""Ten experiments and effects that show how attention, sound and context shape what you experience. You can try several of them while you watch.

Which one surprised you most? Tell us in the comments.

TIPS
Headphones help with #10. Watch #7 on a larger screen if you can. If color differences are hard to see, skip the test in #4 and follow the explanation. There is a small flash in #7, never over the whole screen.

CHAPTERS
0:00 What do you really see?
"""+''.join(f'{f(st("card%d"%n))} #{n} {s}\n' for n,i,s in C)+f'{f(st("most"))} Which one surprised you?\n'
d+='\nThe demonstrations are our own drawings and sounds, not recordings of the studies. The drawn mouth in #5 is an illustration, not a tested speech experiment. Not everyone experiences each effect. The voice is computer-made.\n\nPHOTOS (examples, not from the studies; cropped to fit)\n'
lic={}
for n in range(10,0,-1):q=PH[str(n)];u,x=X[str(n)];d+=f"#{n} {q['maker']}, {q['licence']}: {q['source']}\n";u and lic.setdefault(q['licence'],u)
d+='#8 also: production Nolanus, lighting assistance Danny B.\nThe cropped CC BY-SA photos keep their own licence. Licences: '+', '.join(lic.values())+'\n\nSTUDIES\n'
S=['Cherry 1953: https://jontalle.web.engr.illinois.edu/Public/Cherry-2ear-speech.53.pdf','Ebbinghaus illusion: https://pubmed.ncbi.nlm.nih.gov/34364022/','Adelson 1993: https://persci.mit.edu/pub_pdfs/judgment93.pdf','Eagleman and Sejnowski 2000: https://eagleman.com/papers/EaglemanSejnowskiScience2000.pdf','Botvinick and Cohen 1998: https://www.psychology.mcmaster.ca/bennett/psy720/readings/m5/botvinick.pdf','McGurk and MacDonald 1976: https://doi.org/10.1038/264746a0','Stroop 1935: https://csusm.diehr.com/psyc393/readings/CogLab/Stroop-1935.pdf','Loftus and Palmer 1974: https://web.stanford.edu/class/psych205/papers/Loftus-Palmer-1974.pdf','Simons and Levin 1998: https://gwern.net/doc/psychology/cognitive-bias/illusion-of-depth/1998-simons.pdf','Simons and Chabris 1999: https://www.chabris.com/Simons1999.pdf']
d+='\n'.join(S)+'\n\n#Top10 #Psychology #MindTricks'
assert len(d)<5000 and '<' not in d,len(d);open('desc.txt','w').write(d)
open('description.md','w').write('# YouTube: ready to copy\n\n## Title\n\n10 Mind Tricks Your Brain Plays on You\n\n## Description\n\n```text\n'+d+'\n```\n\n## Files\n\n- Video: `video-v2.mp4`\n- Thumbnail: `thumbnail-v1.jpg`\n- English subtitles: `video-v2.srt`\n')
open('credits.md','w').write('# Photo credits\n\nEvery photo was opened and checked for the maker and the licence before it went into the video. All of them may be used for free, also on a channel with ads. On screen each one is called an example. Maker and licence are on screen and in the YouTube description.\n\n| Nr | Maker | Licence | Source | What it shows |\n|---|---|---|---|---|\n'+''.join(f"| {n} | {PH[str(n)]['maker']} | {'['+PH[str(n)]['licence']+']('+X[str(n)][0]+')' if X[str(n)][0] else PH[str(n)]['licence']} | [page]({PH[str(n)]['source']}) | {X[str(n)][1]} |\n" for n,_,_ in C)+'\nPhoto 8 also names Nolanus (production) and Danny B. (lighting assistance). The photos were cropped to fit; every cropped CC BY-SA photo keeps its own CC BY-SA licence. That does not change the licence of the rest of the video.\n\n**Font:** Barlow Condensed (SIL Open Font License). Drawings, music, sound effects and test sounds were made for this video.\n')
def cut(x):
    if len(x)<=80:return [x]
    W=[i for i,c in enumerate(x) if c==' ' and 18<i<len(x)-18];b=min(W,key=lambda i:abs(i-len(x)/2)-(22 if x[i-1] in ',:;' else 9 if x[i+1:].split(' ')[0] in('and','that','which','because','to','for','of','with','if') else 0))
    return cut(x[:b])+cut(x[b+1:])
o=[];n=0;ts=lambda t:'%02d:%02d:%02d,%03d'%(t//3600,t//60%60,t%60,round(t%1*1000)%1000)
for q in J:
    L=cut(q['text']);tot=sum(map(len,L));t=q['start']+OFF
    for s in L:e=t+(q['end']-q['start'])*len(s)/tot;n+=1;o.append(f'{n}\n{ts(t)} --> {ts(e)}\n'+'\n'.join(textwrap.wrap(s,44))+'\n');t=e
open('video-v2.srt','w').write('\n'.join(o));print(len(d),n,max(len(x.split('\n'))-3 for x in o))
