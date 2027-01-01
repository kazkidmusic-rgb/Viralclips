import json,re,textwrap,math,urllib.parse as U
V='video-v2';OFF=3.25;J=json.load(open('vo.json'));end=lambda i:J[i]['end'];f=lambda t:'%d:%02d'%(int(t)//60,int(t)%60)
C=[(10,4,'The beavers with parachutes'),(9,14,'The octopus that got out'),(8,22,'Happy Feet'),(7,35,'The orangutan and the plant'),(6,43,'Delta and Dawn'),(5,53,'Sir Nils Olav'),(4,61,'The crows that know a face'),(3,69,'The whale in a harness'),(2,80,'The leopard seal and the diver'),(1,89,'The raccoon on the tower')]
P=open('pk.md').read();SRC=re.search(r'Sources\n(.*?)\n\nArtwork',P,re.S)[1]
d="""A raccoon climbs an office tower, and nobody can get it down. Ten real animal encounters that sound invented, told with the evidence behind them. Some have an explanation, and some are still a mystery.

Which one would you have refused to believe? Tell us in the comments.

CHAPTERS
0:00 The raccoon that went up
"""+''.join(f'{f(math.ceil(OFF+end(i)+1.0))} #{n} {s}\n' for n,i,s in C)+f'{f(math.ceil(OFF+J[103]["start"]))} Which one would you have refused to believe?\n'
d+='\nThe drawings are our own reconstructions, not photos or recordings of the events. The voice is computer generated. Please leave wild animals alone: these encounters are not an example to follow.\n\nSOURCES\n'+SRC+'\n\nArtwork, animation and sound: Top 10 Flipbook\n\n#Top10 #Animals #TrueStories'
assert len(d)<5000 and '<' not in d,len(d);open('desc.txt','w').write(d)
open('description.md','w').write('# YouTube: ready to copy\n\n## Title\n\n10 Animal Encounters That Sound Invented\n\n## Description\n\n```text\n'+d+f'\n```\n\n## Files\n\n- Video: `{V}.mp4`\n- Thumbnail: `thumbnail-v1.jpg`\n- Subtitles: `{V}.srt` (English)\n\n## In Studio\n\n- The owner adds the end screen: two videos at the smallest size, bottom left and right, and the subscribe button top right. The fit was not checked in Studio yet.\n- AI question: our advice is in `originality-v2.md`. The owner chooses.\n')
open('credits.md','w').write('# Credits\n\nThere are no photos, film or music by others in this video.\n\n- **Drawings and animation:** Top 10 Flipbook, drawn by our own program.\n- **Music and sound effects:** calculated by our own program, written for this video. The logo sound and the set of effects are the same in every video.\n- **Voice:** Kokoro, an open computer voice (Apache 2.0).\n- **Font:** Barlow Condensed (SIL Open Font License).\n- **Facts:** see the sources in `description.md` and in `sources-v4.md`.\n')
def cut(x):
    if len(x)<=80:return [x]
    W=[i for i,c in enumerate(x) if c==' ' and 18<i<len(x)-18];b=min(W,key=lambda i:abs(i-len(x)/2)-(22 if x[i-1] in ',:;' else 9 if x[i+1:].split(' ')[0] in('and','that','which','because','to','for','of','with','if') else 0));return cut(x[:b])+cut(x[b+1:])
o=[];n=0;ts=lambda t:'%02d:%02d:%02d,%03d'%(t//3600,t//60%60,t%60,round(t%1*1000)%1000)
for q in J:
    L=cut(q['text']);tot=sum(map(len,L));t=q['start']+OFF
    for s in L:e=t+(q['end']-q['start'])*len(s)/tot;n+=1;o.append(f'{n}\n{ts(t)} --> {ts(e)}\n'+'\n'.join(textwrap.wrap(s,44))+'\n');t=e
open(V+'.srt','w').write('\n'.join(o));print(len(d),n,max(len(x.split('\n'))-3 for x in o))
