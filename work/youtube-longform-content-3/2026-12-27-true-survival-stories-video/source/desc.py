import json,re,textwrap
OFF=3.25;J=json.load(open('vo.json'));end=lambda i:J[i]['end']
C=[(10,5,'Yosemite'),(9,19,'Echo Canyon, Zion'),(8,32,'Big Bend'),(7,45,'Joshua Tree'),(6,59,'Mount Rainier'),(5,83,'Sol Duc, Olympic'),(4,97,'Seven Stream, Olympic'),(3,110,'Denali'),(2,126,'Douglas Mawson, Antarctica'),(1,148,'Elephant Island')]
f=lambda t:'%d:%02d'%(int(t)//60,int(t)%60)
PH=json.load(open('photos/cards.json'))['cards'];X=json.load(open('chosen.json'))
d="""Ten real accounts of survival and rescue, from a night on a cliff in Yosemite to 138 days on Elephant Island. We follow the published records, and where a report leaves a detail unknown, we leave it unknown too.

Which one will you remember? Tell us in the comments.

CHAPTERS
0:00 Ten real accounts
"""+''.join(f'{f(__import__('math').ceil(OFF+end(i)+1.15))} #{n} {s}\n' for n,i,s in C)+f'{f(__import__('math').ceil(OFF+J[171]["start"]))} Which one will you remember?\n'
d+='\nThe people in this video are drawings, not portraits. Maps are sketches, not to scale. This is not safety advice: ask the park before you go. The voice is computer-made.\n\nPHOTOS (cropped to fit; most show the area, not the event)\nThe pictures at #10, #2 and #1 are our own drawings.\n'
lic={}
for n in range(10,0,-1):
    q=PH[str(n)];u,x=X[str(n)]
    if 'illustration' in q['licence']:continue
    d+=f"#{n} {q['maker']}, {q['licence']}: {q['source']}\n";u and lic.setdefault(q['licence'],u)
d+='The cropped CC BY-SA photos keep their own licence. Licences: '+', '.join(lic.values())+'\n\nSOURCES\n'
S=['#10 https://www.nps.gov/yose/blogs/lost-and-unprepared-in-tenaya-canyon.htm', '#9 https://www.nps.gov/zion/learn/news/sarholiday.htm', '#8 https://www.nps.gov/bibe/learn/news/missing-hiker-found.htm', '#7 https://www.nps.gov/jotr/learn/news/rosenthal5.htm', '#7 (the hat) https://www.cbsnews.com/news/hiker-found-in-miracle-rescue/', '#6 https://www.nps.gov/mora/learn/news/sar-3-2-2020.htm', '#5 https://www.nps.gov/olym/learn/news/overduehikerfound.htm', '#4 https://www.nps.gov/olym/learn/news/search-for-overdue-backpacker-missing-for-a-week-ends-with-a-rescue.htm', '#3 https://www.nps.gov/dena/planyourvisit/mountaineering-reports-2000s.htm', '#2 https://mawsonshuts.antarctica.gov.au/cape-denison/mawsons-fatal-journey/hanging-by-a-thread/ and https://mawsonshuts.antarctica.gov.au/cape-denison/mawsons-fatal-journey/last-gasp/', '#1 https://www.rgs.org/media/ev4lehtv/wseshackletonexpeditiontimeline.pdf and https://www.rsgs.org/blog/shackleton-and-the-men-on-elephant-island-a-brotherhood-of-the-sea']
d+='\n'.join(S)+'\n\n#Top10 #Survival #TrueStories'
assert len(d)<5000 and '<' not in d,len(d);open('desc.txt','w').write(d)
open('description.md','w').write('# YouTube: ready to copy\n\n## Title\n\n10 True Survival Stories That Sound Impossible\n\n## Description\n\n```text\n'+d+'\n```\n\n## Files\n\n- Video: `video-v5.mp4`\n- Thumbnail: `thumbnail-v4.jpg`\n- English subtitles: `video-v5.srt`\n')
open('credits.md','w').write('# Photo credits\n\nNumbers 10, 2 and 1 are original drawings made for this video, not photos. Every photo was opened and checked for the maker and the licence before it went into the video. All of them may be used for free, also on a channel with ads. On screen it says what each photo shows. Maker and licence are on screen and in the YouTube description.\n\n| Nr | Maker | Licence | Source | What it shows |\n|---|---|---|---|---|\n'+''.join(f"| {n} | {PH[str(n)]['maker']} | {'['+PH[str(n)]['licence']+']('+X[str(n)][0]+')' if X[str(n)][0] else PH[str(n)]['licence']} | {'made for this video' if 'illustration' in PH[str(n)]['licence'] else '[page]('+PH[str(n)]['source']+')'} | {X[str(n)][1]} |\n" for n,_,_ in C)+'\n**Font:** Barlow Condensed (SIL Open Font License). Drawings, music and sound effects were made for this video.\n')
def cut(x):
    if len(x)<=80:return [x]
    W=[i for i,c in enumerate(x) if c==' ' and 18<i<len(x)-18];b=min(W,key=lambda i:abs(i-len(x)/2)-(22 if x[i-1] in ',:;' else 9 if x[i+1:].split(' ')[0] in('and','that','which','because','to','for','of','with','if') else 0))
    return cut(x[:b])+cut(x[b+1:])
o=[];n=0;ts=lambda t:'%02d:%02d:%02d,%03d'%(t//3600,t//60%60,t%60,round(t%1*1000)%1000)
for q in J:
    L=cut(q['text']);tot=sum(map(len,L));t=q['start']+OFF
    for s in L:e=t+(q['end']-q['start'])*len(s)/tot;n+=1;o.append(f'{n}\n{ts(t)} --> {ts(e)}\n'+'\n'.join(textwrap.wrap(s,44))+'\n');t=e
open('video-v5.srt','w').write('\n'.join(o));print(len(d),n,max(len(x.split('\n'))-3 for x in o))
