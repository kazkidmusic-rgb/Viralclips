import json,re,textwrap
OFF=3.25;J=json.load(open('vo.json'));end=lambda i:J[i]['end']
C=[(10,4,'The giant cheese'),(9,12,'The fair on the river'),(8,20,'Emus in the wheat'),(7,30,'The lost patents'),(6,39,'The year without a summer'),(5,48,'The littering fine'),(4,59,'The missing Mona Lisa'),(3,66,'The molasses flood'),(2,77,'The pig and the border'),(1,92,'The telegraph and the sun')]
f=lambda t:'%d:%02d'%(int(t)//60,int(t)%60)
d="""A town makes a cheese that weighs more than a thousand pounds. An army is sent to deal with birds. Two telegraph operators switch off their batteries and keep talking. Ten events from history that sound made up, and what really happened.

Which one is hardest to believe? Tell us in the comments.

CHAPTERS
0:00 It all really happened
"""+''.join(f'{f(__import__('math').ceil(OFF+end(i)+1.0))} #{n} {s}\n' for n,i,s in C)+f'{f(__import__('math').ceil(OFF+J[101]["start"]))} Which one is hardest to believe?\n'
PH=json.load(open('photos/cards.json'))['cards']
d+='\nPeople and scenes are our own drawings of what the sources describe. Papers and quotes in the drawings are in our own words. The voice is computer-made.\n\nPICTURES ON THE NUMBER CARDS (only cropped and resized)\n'
for n in range(10,0,-1):q=PH[str(n)];d+=f"#{n} {q['maker']}, {q['licence']}: {__import__('urllib.parse').parse.quote(q['source'],safe=':/,()')}\n"
d+='Cropped photos keep their own licence. Licences: https://creativecommons.org/licenses/by/2.0/ , https://creativecommons.org/licenses/by/3.0/ , https://creativecommons.org/licenses/by-sa/3.0/\n\nSOURCES\n'
S=['#10 https://www.monticello.org/encyclopedia/mammoth-cheese/','#9 https://www.londonmuseum.org.uk/collections/v/object-538157/broadside-frost-fair-paper/','#8 https://www.naa.gov.au/blog/environmental-issues-not-so-distant-past','#8 https://www.abc.net.au/news/2022-12-10/great-emu-war-90-years-on-army-wheatbelt-battle-history/101752238','#7 https://www.archives.gov/nhprc/newsletter/2013/june','#7 https://unwritten-record.blogs.archives.gov/2020/08/18/rg-241-restored-patents-now-fully-digitized-and-available-online/','#6 https://www.nps.gov/articles/000/1816-the-year-without-summer.htm','#5 https://www.nasa.gov/history/40-years-ago-skylab-reenters-earths-atmosphere/','#5 https://esperancemuseum.com.au/skylab/','#5 https://www.guinnessworldrecords.com/world-records/114725-first-fine-for-littering-from-space','#4 https://guides.loc.gov/chronicling-america-theft-mona-lisa/introduction','#4 https://musee.louvre.fr/en/explore/the-palace/from-the-mona-lisa-to-the-wedding-feast-at-cana','#3 https://www.boston.gov/news/100-years-ago-today-molasses-crashes-through-bostons-north-end','#2 https://www.nps.gov/sajh/learn/historyculture/the-pig-war.htm','#2 https://www.nps.gov/places/lyman-cutlar-homestead.htm','#1 https://www.nationalacademies.org/read/10249/chapter/5','#1 https://www.weather.gov/safety/space']
d+='\n'.join(S)+'\n\n#Top10 #History #TrueStories'
assert len(d)<5000 and '<' not in d,len(d);open('desc.txt','w').write(d)
open('description.md','w').write('# YouTube: ready to copy\n\n## Title\n\n10 Historical Events That Sound Made Up\n\n## Description\n\n```text\n'+d+'\n```\n\n## Files\n\n- Video: `video-v1.mp4`\n- Thumbnail: `thumbnail-v1.jpg`\n- English subtitles: `video-v1.srt`\n')
T={10:'The giant cheese from Ingersoll, Ontario, 1866. Not the one from the story. Library and Archives Canada, C-008564, James A. Crawford fonds',9:'The fair on the Thames, 4 February 1814, a print after Luke Clennell',8:'Emus near Omeo, Victoria. Not Western Australia, where the story takes place',7:'A patent model from 1872 by Michael A. Foster, so from after the fire. Missouri Historical Society',6:'The crater of Mount Tambora, 2011',5:'Skylab, photographed by the last crew, 8 February 1974',4:'The empty place in the Louvre after the theft, 1911. Maker unknown',3:'Commercial Street after the flood, January 1919. Boston Public Library',2:'English Camp, San Juan Island, 2003',1:'The sunspots as Richard Carrington drew them on 1 September 1859'}
LK={'CC BY 2.0':'by/2.0','CC BY 3.0':'by/3.0','CC BY-SA 3.0':'by-sa/3.0'};Q=__import__('urllib.parse').parse.quote
open('credits.md','w').write('# Credits\n\nThe maker and licence of every picture come from its page on Wikimedia Commons, read on 29 December 2026. Each picture is used under the licence in this table. "Public domain" is what that page says. It is not a guarantee for every country. Maker and licence are also on screen and in the YouTube description.\n\n| Nr | Maker | Licence | Source | What it shows |\n|---|---|---|---|---|\n'+''.join(f"| {n} | {PH[str(n)]['maker']} | "+(f"[{PH[str(n)]['licence']}](https://creativecommons.org/licenses/{LK[PH[str(n)]['licence']]}/)" if PH[str(n)]['licence'] in LK else 'public domain')+f" | [page]({Q(PH[str(n)]['source'],safe=':/,').replace('(','%28').replace(')','%29')}) | {T[n]} |\n" for n in range(10,0,-1))+'\nEverything else is our own drawing. The Mona Lisa in the scenes is our own simple sketch.\n\n**Font:** Barlow Condensed (SIL Open Font License). Drawings, music and sound effects were made for this video.\n')
def cut(x):
    if len(x)<=80:return [x]
    W=[i for i,c in enumerate(x) if c==' ' and 18<i<len(x)-18];b=min(W,key=lambda i:abs(i-len(x)/2)-(22 if x[i-1] in ',:;' else 9 if x[i+1:].split(' ')[0] in('and','that','which','because','to','for','of','with','if') else 0))
    return cut(x[:b])+cut(x[b+1:])
o=[];n=0;ts=lambda t:'%02d:%02d:%02d,%03d'%(t//3600,t//60%60,t%60,round(t%1*1000)%1000)
for q in J:
    L=cut(q['text']);tot=sum(map(len,L));t=q['start']+OFF
    for s in L:e=t+(q['end']-q['start'])*len(s)/tot;n+=1;o.append(f'{n}\n{ts(t)} --> {ts(e)}\n'+'\n'.join(textwrap.wrap(s,44))+'\n');t=e
open('video-v1.srt','w').write('\n'.join(o));print(len(d),n,max(len(x.split('\n'))-3 for x in o))
