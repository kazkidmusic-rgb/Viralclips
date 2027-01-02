import json,re,textwrap
OFF=3.25;J=json.load(open('vo.json'));end=lambda i:J[i]['end']
C=[(10,9,'The psychic who wrote to everybody'),(9,22,'The bargain'),(8,32,'A very important letter'),(7,47,'The reported robbery'),(6,58,'The woman in the will'),(5,72,'The diner encounter'),(4,87,'The fruit sellers'),(3,101,'The inspector on the case'),(2,117,'Something heavy'),(1,133,'The coffin')]
f=lambda t:'%d:%02d'%(int(t)//60,int(t)%60)
PH=json.load(open('photos/cards.json'))['cards'];X=json.load(open('chosen.json'))
d="""A coffin on a night train. A chance encounter at a diner. A gang with a very cheerful name. Ten real cases from the history of the American post office, and how each one ended.

Which case would you have solved? Tell us in the comments.

CHAPTERS
0:00 Something in the mail car
"""+''.join(f'{f(__import__('math').ceil(OFF+end(i)+1.6))} #{n} {s}\n' for n,i,s in C)+f'{f(__import__('math').ceil(OFF+J[159]["start"]))} Which one would you have solved?\n'
d+='\nPeople and scenes are our own drawings of what the sources describe. The letters on screen are in our own words, because we don’t have the originals. The stories about the past come mostly from the Postal Inspection Service itself. The voice is computer-made.\n\nPHOTOS (only cropped and resized)\n'
lic={}
for n in range(10,0,-1):q=PH[str(n)];u,x=X[str(n)];d+='#9 our own drawing\n' if n==9 else f"#{n} {q['maker']}, {q['licence']}: {q['source']}"+(' and https://www.loc.gov/item/2016802656/' if n==8 else '')+'\n';u and lic.setdefault(q['licence'],u)
d+='Cropped photos keep their own licence. Licences: '+', '.join(lic.values())+'\n\nSOURCES\n'
S=['#10 https://www.justice.gov/usao-nj/pr/long-time-fugitive-sentenced-70-months-incarceration-multimillion-dollar-mail-fraud', '#9 https://www.uspis.gov/history-spotlight-2023/chasing-down-the-counterfeiters', '#8 https://www.uspis.gov/history-spotlight-2023/the-case-of-a-b-potter', '#7 https://www.justice.gov/archive/usao/md/news/archive/FormerCharlesCountyPostmasterSentencedTo9MonthsinPrisonforStealingStamps.html', '#6 https://www.uspis.gov/history-spotlight-2023/ella-mcclendon-the-mystery-woman', '#6 https://case-law.vlex.com/vid/in-re-nicholas-will-892004481', '#5 https://www.uspis.gov/history-spotlight/callahan-gang', '#5 https://oregonnews.uoregon.edu/lccn/sn83025138/1912-03-30/ed-1/seq-3/', '#4 https://www.uspis.gov/history-spotlight-2023/black-hand-gang', '#3 https://www.uspis.gov/history-spotlight-2023/rondout-train-robbery', '#3 https://oregonnews.uoregon.edu/lccn/sn96088108/1924-11-29/ed-1/seq-2/ocr/', '#2 https://www.uspis.gov/history-spotlight/recovery-missions', '#1 https://www.uspis.gov/history-spotlight-2023/smart-corpse']
d+='\n'.join(S)+'\n\n#Top10 #History #TrueStories'
assert len(d)<5000 and '<' not in d,len(d);open('desc.txt','w').write(d)
open('description.md','w').write('# YouTube: ready to copy\n\n## Title\n\n10 Post Office Cases That Sound Made Up\n\n## Description\n\n```text\n'+d+'\n```\n\n## Files\n\n- Video: `video-v5.mp4`\n- Thumbnail: `thumbnail-v1.jpg`\n- English subtitles: `video-v5.srt`\n')
open('credits.md','w').write('# Photo credits\n\nEvery photo was opened and checked for the maker and the licence before it went into the video. Each photo is used under the licence in this table. For the Denver print the Library of Congress knows of no restrictions. That is its own statement, not a guarantee for every country. On screen it says what each photo shows. Maker and licence are on screen and in the YouTube description.\n\n| Nr | Maker | Licence | Source | What it shows |\n|---|---|---|---|---|\n'+''.join(f"| {n} | {PH[str(n)]['maker']} | {'['+PH[str(n)]['licence']+']('+X[str(n)][0]+')' if X[str(n)][0] else PH[str(n)]['licence']} | {'our own drawing' if n==9 else '[page]('+PH[str(n)]['source'].split(' ')[0]+')'} | {X[str(n)][1]} |\n" for n,_,_ in C)+'\n**Font:** Barlow Condensed (SIL Open Font License). Drawings, music and sound effects were made for this video.\n')
def cut(x):
    if len(x)<=80:return [x]
    W=[i for i,c in enumerate(x) if c==' ' and 18<i<len(x)-18];b=min(W,key=lambda i:abs(i-len(x)/2)-(22 if x[i-1] in ',:;' else 9 if x[i+1:].split(' ')[0] in('and','that','which','because','to','for','of','with','if') else 0))
    return cut(x[:b])+cut(x[b+1:])
o=[];n=0;ts=lambda t:'%02d:%02d:%02d,%03d'%(t//3600,t//60%60,t%60,round(t%1*1000)%1000)
for q in J:
    L=cut(q['text']);tot=sum(map(len,L));t=q['start']+OFF
    for s in L:e=t+(q['end']-q['start'])*len(s)/tot;n+=1;o.append(f'{n}\n{ts(t)} --> {ts(e)}\n'+'\n'.join(textwrap.wrap(s,44))+'\n');t=e
open('video-v5.srt','w').write('\n'.join(o));print(len(d),n,max(len(x.split('\n'))-3 for x in o))
