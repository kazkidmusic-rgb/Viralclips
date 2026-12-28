import json,re,textwrap
OFF=3.25;J=json.load(open('vo.json'));end=lambda i:J[i]['end']
N={10:'The wrong word',9:'Two circles',8:'Two squares',7:'The late flash',6:'The wrong balloon',5:'The vanishing dot',4:'The town',3:'What changed?',2:'Twelve spots',1:'Just count'}
import run,math
SC=dict(zip(run.NAME,run.T0));C=[(n,0,N[n]) for n in range(10,0,-1)]
f=lambda t:'%d:%02d'%(int(t)//60,int(t)%60)
PH=json.load(open('photos/cards.json'))['cards'];X=json.load(open('chosen.json'))
d="""Ten small tests, and your brain is your opponent. Beat the trick and you get the point. If it fools you, your brain gets it.

Keep score. How many points out of ten did your brain take? Tell us in the comments. No spoilers, please.

Sensitive to flashes or movement? A mark flashes once a second at #7: skip to %s. A spiral turns at #4: skip to %s. The picture blinks at #3: skip to %s. Skipped rounds don't count.

CHAPTERS
0:00 You against your brain
"""+''.join(f"{f(math.ceil(OFF+SC[f'card{n}']))} #{n} {s}\n" for n,_,s in C)+f'{f(math.ceil(OFF+SC['closing']))} Who won?\n'
for n in(6,3,2):d=d.replace('%s',f(math.ceil(OFF+SC[f'card{n}'])),1)
d+='\nThe tests are our own drawings, based on published research. They do not work for everyone. The voice is computer-made.\n\nPHOTOS (cropped and resized)\n'
lic={}
for n in range(10,0,-1):q=PH[str(n)];u,x=X[str(n)];d+=f"#{n} {q['maker']}, {q['licence']}: {q['source']}\n";u and lic.setdefault(q['licence'],u)
d+='Cropped photos keep their own licence. Licences: '+', '.join(lic.values())+'\n\nSOURCES\n'
S=['#10 https://psychclassics.yorku.ca/Stroop/', '#9 https://pubmed.ncbi.nlm.nih.gov/29499478/', '#8 https://persci.mit.edu/gallery/checkershadow/', '#7 https://www.nature.com/articles/370256b0', '#7 https://pmc.ncbi.nlm.nih.gov/articles/PMC5268412', '#6 https://www.exploratorium.edu/snacks/afterimage', '#5 https://www.exploratorium.edu/snacks/blind-spot', '#5 https://pubmed.ncbi.nlm.nih.gov/17034833/', '#4 https://pubmed.ncbi.nlm.nih.gov/21709221/', '#3 https://journals.sagepub.com/doi/10.1111/j.1467-9280.1997.tb00427.x', '#2 https://pubmed.ncbi.nlm.nih.gov/16423702/', '#1 https://www.chabris.com/Simons1999.pdf']
d+='\n'.join(S)+'\n\n#Top10 #MindTricks #OpticalIllusions'
assert len(d)<5000 and '<' not in d,len(d);open('desc.txt','w').write(d)
open('description.md','w').write('# YouTube: ready to copy\n\n## Title\n\n10 Mind Tricks Your Brain Plays on You\n\n## Description\n\n```text\n'+d+'\n```\n\n## Files\n\n- Video: `video-v5.mp4`\n- Thumbnail: `thumbnail-v3.jpg`\n- English subtitles: `video-v5.srt`\n')
open('credits.md','w').write('# Photo credits\n\nEvery photo was opened and checked for the maker and the licence before it went into the video. All of them may be used for free, also on a channel with ads. On screen it says what each photo shows. Maker and licence are on screen and in the YouTube description.\n\n| Nr | Maker | Licence | Source | What it shows |\n|---|---|---|---|---|\n'+''.join(f"| {n} | {PH[str(n)]['maker']} | {'['+PH[str(n)]['licence']+']('+X[str(n)][0]+')' if X[str(n)][0] else PH[str(n)]['licence']} | [page]({PH[str(n)]['source'].split(' ')[0]}) | {X[str(n)][1]} |\n" for n,_,_ in C)+'\n**Font:** Barlow Condensed (SIL Open Font License). Drawings, music and sound effects were made for this video.\n')
def cut(x):
    if len(x)<=80:return [x]
    W=[i for i,c in enumerate(x) if c==' ' and 18<i<len(x)-18];b=min(W,key=lambda i:abs(i-len(x)/2)-(22 if x[i-1] in ',:;' else 9 if x[i+1:].split(' ')[0] in('and','that','which','because','to','for','of','with','if') else 0))
    return cut(x[:b])+cut(x[b+1:])
o=[];n=0;ts=lambda t:'%02d:%02d:%02d,%03d'%(t//3600,t//60%60,t%60,round(t%1*1000)%1000)
for q in J:
    L=cut(q['text']);tot=sum(map(len,L));t=q['start']+OFF
    for s in L:e=t+(q['end']-q['start'])*len(s)/tot;n+=1;o.append(f'{n}\n{ts(t)} --> {ts(e)}\n'+'\n'.join(textwrap.wrap(s,44))+'\n');t=e
open('video-v5.srt','w').write('\n'.join(o));print(len(d),n,max(len(x.split('\n'))-3 for x in o))
