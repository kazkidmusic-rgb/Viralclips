import json,re,textwrap
OFF=3.25;J=json.load(open('vo.json'));end=lambda i:J[i]['end'];M=json.load(open('meta.json'))
C=[(10,6,'Alcatraz, California'),(9,15,'Kennecott, Alaska'),(8,25,'Carlsbad Cavern, New Mexico'),(7,35,'Nāhuku, Hawaiʻi'),(6,46,'Bodie, California'),(5,57,'Racetrack Playa, California'),(4,68,'Fort Jefferson, Florida'),(3,77,'Mammoth Cave, Kentucky'),(2,86,'Norris Geyser Basin, Yellowstone'),(1,98,'Bumpass Hell, Lassen Volcanic')]
f=lambda t:'%d:%02d'%(int(t)//60,int(t)%60)
PH=json.load(open('chosen.json')) # nr -> [key, maker, licence, licence url, note]
page=lambda k:'https://commons.wikimedia.org/wiki/'+M[k]['title'].replace(' ','_')
d='''From an island prison to a cave without daylight and ground that hisses with steam: ten real places in the United States that can feel like a nightmare, and what science and history say about them. No ghost stories needed.

Which one would you least like to visit alone? Tell us in the comments.

CHAPTERS
0:00 Ten unsettling places
'''+''.join(f'{f(OFF+end(i)+.47)} #{n} {s}\n' for n,i,s in C)+f'{f(OFF+end(111)+.47)} Which one would you not visit alone?\n'
d+='\nThe ranking is about atmosphere, not a measurement. The drawings are simplified illustrations. The photos marked REAL PHOTO are real. If you visit, stay on the marked trails and leave everything as you found it.\n\nPHOTOS (cropped to fit)\n'
lic={}
for n in range(10,0,-1):k,m,l,u,x=PH[str(n)];d+=f'#{n} {m}, {l}: {page(k)}\n';u and lic.setdefault(l,u)
d+='Licences: '+', '.join(lic.values())+'\nThe cropped version of photo #1 is shared under CC BY-SA 2.0 as well.\n\nSOURCES\n'
S=['https://www.nps.gov/goga/thebiglockup.htm','https://www.nps.gov/wrst/learn/historyculture/kennecott-mines-national-historic-landmark.htm','https://www.nps.gov/places/carlsbad-cavern.htm','https://www.nps.gov/places/nahuku.htm','https://www.parks.ca.gov/?page_id=26330','https://doi.org/10.1371/journal.pone.0105948','https://www.nps.gov/deva/learn/news/racetrack.htm','https://www.nps.gov/articles/000/fort-jefferson-tour.htm','https://www.nps.gov/maca/learn/nature/how-mammoth-cave-formed.htm','https://www.usgs.gov/volcanoes/yellowstone/science/yellowstones-active-hydrothermal-system','https://www.nps.gov/lavo/planyourvisit/exploring-the-hydrothermal-areas.htm']
d+='\n'.join(S)+'\n\n#Top10 #Travel #Nature'
assert len(d)<5000 and '<' not in d,len(d);open('desc.txt','w').write(d)
open('description.md','w').write('# YouTube: ready to copy\n\n## Title\n\n10 Real Places in America That Feel Like a Nightmare\n\n## Description\n\n```text\n'+d+'\n```\n\n## Files\n\n- Video: `video-v2.mp4`\n- Thumbnail: `thumbnail-v1.jpg`\n- English subtitles: `video-v2.srt`\n')
open('credits.md','w').write('# Photo credits\n\nEvery photo was opened and checked for the right place, the maker and the licence before it went into the video. All of them may be used for free, also on a channel with ads. The maker and licence are on screen and in the YouTube description. Public domain here means made by US government staff or released by the maker.\n\n| Nr | Place | Maker | Licence | Source | Note |\n|---|---|---|---|---|---|\n'+''.join('| {} | {} | {} | {} | [page]({}) | {} |\n'.format(n,s.split(',')[0],PH[str(n)][1],f'[{PH[str(n)][2]}]({PH[str(n)][3]})' if PH[str(n)][3] else PH[str(n)][2],page(PH[str(n)][0]),PH[str(n)][4]) for n,_,s in C)+'\n**Font:** Barlow Condensed (SIL Open Font License). Drawings, music and sound effects were made for this video.\n')
def cut(x):
    if len(x)<=80:return [x]
    W=[i for i,c in enumerate(x) if c==' ' and 18<i<len(x)-18];b=min(W,key=lambda i:abs(i-len(x)/2)-(22 if x[i-1] in ',:;' else 9 if x[i+1:].split(' ')[0] in('and','that','which','because','to','for','of','with','if') else 0))
    return cut(x[:b])+cut(x[b+1:])
o=[];n=0;ts=lambda t:'%02d:%02d:%02d,%03d'%(t//3600,t//60%60,t%60,round(t%1*1000)%1000)
for q in J:
    L=cut(q['text']);tot=sum(map(len,L));t=q['start']+OFF
    for s in L:e=t+(q['end']-q['start'])*len(s)/tot;n+=1;o.append(f'{n}\n{ts(t)} --> {ts(e)}\n'+'\n'.join(textwrap.wrap(s,44))+'\n');t=e
open('video-v2.srt','w').write('\n'.join(o));print(len(d),n,max(len(x.split('\n'))-3 for x in o))
