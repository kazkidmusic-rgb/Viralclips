import json,re,textwrap,math,urllib.parse as U
V='video-v1';OFF=3.25;J=json.load(open('vo.json'));end=lambda i:J[i]['end'];f=lambda t:'%d:%02d'%(int(t)//60,int(t)%60)
C=[(10,3,'The pitted windshields'),(9,11,'The Brown Mountain lights'),(8,21,'The night of the searchlights'),(7,28,'The Dark Day'),(6,39,'The strange shower'),(5,47,'The red rain'),(4,57,'The sweet smell'),(3,67,'The ghost ship'),(2,78,'The fear of the neighbors'),(1,89,'The man in the funhouse')]
P=open('../s614/out6/package-v6.md').read();SRC=re.search(r'Sources\n(.*?)\n\nArtwork',P,re.S)[1];PH=json.load(open('photos/cards.json'))['cards']
d="""A television crew moves a figure in a funhouse, and the filming stops. Ten real events that sound like horror fiction, told with the evidence behind them. Some have an answer, and some are still open.

Which one would you have believed? Tell us in the comments.

CHAPTERS
0:00 The figure in the funhouse
"""+''.join(f'{f(math.ceil(OFF+end(i)+1.0))} #{n} {s}\n' for n,i,s in C)+f'{f(math.ceil(OFF+J[103]["start"]))} Which one would you have believed?\n'
d+='\nThe drawings are our own reconstructions, not photos or recordings of the events. Papers in the drawings are in our own words. The voice is computer generated.\n\nPHOTOS ON THE NUMBER CARDS (only cropped and resized)\n'+''.join(f"#{n} {PH[str(n)]['maker']}, {PH[str(n)]['licence']}: {U.quote(PH[str(n)]['source'],safe=':/,()')}\n" for n in(9,4))+'All other pictures are our own drawings.\n\nSOURCES\n'+SRC+'\n\nArtwork, animation and sound: Top 10 Flipbook\n\n#Top10 #History #TrueStories'
assert len(d)<5000 and '<' not in d,len(d);open('desc.txt','w').write(d)
open('description.md','w').write('# YouTube: ready to copy\n\n## Title\n\n10 Real Events That Sound Like Horror Fiction\n\n## Description\n\n```text\n'+d+f'\n```\n\n## Files\n\n- Video: `{V}.mp4`\n- Thumbnail: `thumbnail-v1.jpg`\n- Subtitles: `{V}.srt` (English)\n\n## In Studio\n\n- The owner adds the end screen: two videos at the smallest size, bottom left and right, and the subscribe button top right. The fit was not checked in Studio yet.\n- AI question: our advice is in `originality-v1.md`. The owner chooses.\n')
open('credits.md','w').write('# Credits\n\nMaker and licence come from the picture\'s page on Wikimedia Commons, read on 29 December 2026. The photos are only cropped and resized.\n\n| Nr | Maker | Licence | Source | What it shows |\n|---|---|---|---|---|\n'+''.join(f"| {n} | {PH[str(n)]['maker']} | {PH[str(n)]['licence']} | [page]({U.quote(PH[str(n)]['source'],safe=':/,')}) | {w} |\n" for n,w in((9,'Brown Mountain seen from Beacon Heights on 9 October 2016. A modern view, without the lights'),(4,'The former railroad depot in Mattoon on 20 July 2013. Not a place from the story')))+'\nAll other pictures are our own drawings. "Public domain" is what the page says. It is not a guarantee for every country.\n\n**Font:** Barlow Condensed (SIL Open Font License). Drawings, music and sound effects were made for this video.\n')
def cut(x):
    if len(x)<=80:return [x]
    W=[i for i,c in enumerate(x) if c==' ' and 18<i<len(x)-18];b=min(W,key=lambda i:abs(i-len(x)/2)-(22 if x[i-1] in ',:;' else 9 if x[i+1:].split(' ')[0] in('and','that','which','because','to','for','of','with','if') else 0));return cut(x[:b])+cut(x[b+1:])
o=[];n=0;ts=lambda t:'%02d:%02d:%02d,%03d'%(t//3600,t//60%60,t%60,round(t%1*1000)%1000)
for q in J:
    L=cut(q['text']);tot=sum(map(len,L));t=q['start']+OFF
    for s in L:e=t+(q['end']-q['start'])*len(s)/tot;n+=1;o.append(f'{n}\n{ts(t)} --> {ts(e)}\n'+'\n'.join(textwrap.wrap(s,44))+'\n');t=e
open(V+'.srt','w').write('\n'.join(o));print(len(d),n,max(len(x.split('\n'))-3 for x in o))
