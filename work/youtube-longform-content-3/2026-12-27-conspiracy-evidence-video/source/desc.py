import json,re,textwrap
OFF=3.25;J=json.load(open('vo.json'));end=lambda i:J[i]['end']
C=[(10,8,"Earth's shape"),(9,19,'The Great Moon Hoax'),(8,29,'The Loch Ness monster'),(7,40,'The Bermuda Triangle'),(6,48,'The face on Mars'),(5,59,'Area 51'),(4,66,'Piltdown Man'),(3,75,'The Cardiff Giant'),(2,86,'The Donation of Constantine'),(1,97,'The Apollo landing claim')]
f=lambda t:'%d:%02d'%(int(t)//60,int(t)%60)
PH=json.load(open('photos/cards.json'))['cards'];X=json.load(open('chosen.json'))
d="""Ten famous myths, hoaxes and conspiracy theories, checked against the original records. Pink labels mark a claim, green labels mark the evidence. And where the evidence has limits, we say so.

Which claim surprised you most when you saw the record behind it? Tell us in the comments.

CHAPTERS
0:00 Ten claims, one question
"""+''.join(f'{f(__import__('math').ceil(OFF+end(i)+1.15))} #{n} {s}\n' for n,i,s in C)+f'{f(__import__('math').ceil(OFF+J[111]["start"]))} Which claim surprised you?\n'
d+='\nThe scenes are our own drawings; drawings of a claim are marked. Example numbers are ours. The voice is computer-made.\n\nPHOTOS (only cropped)\n'
PH['3']['source']+=' and https://www.loc.gov/item/2014693762/'
lic={}
for n in range(10,0,-1):q=PH[str(n)];u,x=X[str(n)];d+=f"#{n} {q['maker']}, {q['licence']}: {q['source']}\n";u and lic.setdefault(q['licence'],u)
d+='#6 also: NASA / JPL / Malin Space Science Systems, Mars Global Surveyor, 8 April 2001, public domain: https://commons.wikimedia.org/wiki/File:Mars_face.png\n';d+='The cropped CC BY-SA photos keep their own licence. Licences: '+', '.join(lic.values())+'\n\nSOURCES\n'
S=['#10 https://science.nasa.gov/learn/basics-of-space-flight/chapter2-1/', '#9 https://blogs.loc.gov/folklife/2014/08/the-great-moon-hoax/', '#8 https://www.otago.ac.nz/about/news/newsroom/first-edna-study-of-loch-ness-points-to-something-fishy', '#7 https://oceanservice.noaa.gov/facts/bermudatri.html', '#6 https://science.nasa.gov/photojournal/highest-resolution-view-of-face-on-mars/', '#5 https://www.cia.gov/stories/story/ask-molly-what-really-went-on-at-area-51/', '#4 https://www.nhm.ac.uk/our-science/services/library/collections/piltdown-man.html', '#3 https://www.americanantiquarian.org/Findingaids/cardiff_giant_scrapbook.pdf', '#3 https://blogs.loc.gov/law/2011/08/the-hoax-is-on-you-a-short-question-about-a-tall-tale/', '#2 https://www.loc.gov/exhibits/vatican/arch.html', '#2 https://history.hanover.edu/texts/vallapart1.html', '#2 https://history.hanover.edu/texts/vallapart2.html', '#1 https://science.nasa.gov/astrobiology/missions/', '#1 https://jodrellbank.net/heritage/the-story-of-jodrell-bank/']
d+='\n'.join(S)+'\n\n#Top10 #History #Science'
assert len(d)<5000 and '<' not in d,len(d);open('desc.txt','w').write(d)
open('description.md','w').write('# YouTube: ready to copy\n\n## Title\n\n10 Famous Myths, Hoaxes & Conspiracy Theories Explained\n\n## Description\n\n```text\n'+d+'\n```\n\n## Files\n\n- Video: `video-v7.mp4`\n- Thumbnail: `thumbnail-v1.jpg`\n- English subtitles: `video-v7.srt`\n')
open('credits.md','w').write('# Photo credits\n\nEvery photo was opened and checked for the maker and the licence before it went into the video. All of them may be used for free, also on a channel with ads. On screen it says what each photo shows. Maker and licence are on screen and in the YouTube description.\n\n| Nr | Maker | Licence | Source | What it shows |\n|---|---|---|---|---|\n'+''.join(f"| {n} | {PH[str(n)]['maker']} | {'['+PH[str(n)]['licence']+']('+X[str(n)][0]+')' if X[str(n)][0] else PH[str(n)]['licence']} | [page]({PH[str(n)]['source'].split(' ')[0]}) | {X[str(n)][1]} |\n" for n,_,_ in C)+'| 6 (second) | NASA / JPL / Malin Space Science Systems | public domain | [page](https://commons.wikimedia.org/wiki/File:Mars_face.png) | The same hill, Mars Global Surveyor, 8 April 2001 |\n'+'\n**Font:** Barlow Condensed (SIL Open Font License). Drawings, music and sound effects were made for this video.\n')
def cut(x):
    if len(x)<=80:return [x]
    W=[i for i,c in enumerate(x) if c==' ' and 18<i<len(x)-18];b=min(W,key=lambda i:abs(i-len(x)/2)-(22 if x[i-1] in ',:;' else 9 if x[i+1:].split(' ')[0] in('and','that','which','because','to','for','of','with','if') else 0))
    return cut(x[:b])+cut(x[b+1:])
o=[];n=0;ts=lambda t:'%02d:%02d:%02d,%03d'%(t//3600,t//60%60,t%60,round(t%1*1000)%1000)
for q in J:
    L=cut(q['text']);tot=sum(map(len,L));t=q['start']+OFF
    for s in L:e=t+(q['end']-q['start'])*len(s)/tot;n+=1;o.append(f'{n}\n{ts(t)} --> {ts(e)}\n'+'\n'.join(textwrap.wrap(s,44))+'\n');t=e
open('video-v7.srt','w').write('\n'.join(o));print(len(d),n,max(len(x.split('\n'))-3 for x in o))
