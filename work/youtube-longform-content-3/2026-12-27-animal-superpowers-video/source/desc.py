import json,re,textwrap
OFF=3.25;J=json.load(open('vo.json'));end=lambda i:J[i]['end']
C=[(10,7,'Tokay gecko'),(9,22,'Electric eel'),(8,36,'Bombardier beetle'),(7,51,'Octopus'),(6,67,'Bar-tailed godwit'),(5,84,'Pistol shrimp'),(4,100,'Axolotl'),(3,113,'Wood frog'),(2,133,'Immortal jellyfish'),(1,148,'Can you guess it?')]
f=lambda t:'%d:%02d'%(int(t)//60,int(t)%60)
BY='https://creativecommons.org/licenses/';W='https://commons.wikimedia.org/wiki/File:'
P=[(10,'Tokay gecko',"Hinrich Kaiser (lower half of a double photo with Mark O'Shea)",'CC BY 3.0',BY+'by/3.0/',W+'Tokay_gecko_%28Gekko_gecko%29_adult_male_and_juvenile.jpg','Lower half used, cropped'),
(9,'Electric eel','C. David de Santana et al., 2019','CC BY 4.0',BY+'by/4.0/',W+'Lateral_view_of_Electrophorus_voltai.png','Shown whole. Not the eel that was measured at 860 volts'),
(8,'Bombardier beetle','Shinji Sugiura, in Sugiura & Hayashi 2023, "Bombardiers and assassins", PeerJ','CC BY 4.0',BY+'by/4.0/','https://doi.org/10.7717/peerj.15380','Figure 1A, cropped. The species from the toad test'),
(7,'Octopus','AgainErick','CC BY-SA 4.0',BY+'by-sa/4.0/',W+'Octopus_vulgaris_-_Gewone_octopus_-_Oceanium_-_Diergaarde_Blijdorp_-_Rotterdam_-_hiding_between_the_rocks.jpg','Cropped. Taken in a zoo'),
(6,'Bar-tailed godwit B6','Dan Ruthrauff, USGS','public domain','https://www.usgs.gov/media/images/juvenile-bar-tailed-godwit-b6-after-capture','https://www.usgs.gov/media/images/juvenile-bar-tailed-godwit-b6-after-capture','Cropped. B6 itself, before the flight'),
(5,'Pistol shrimp','Robert Aguilar, Smithsonian Environmental Research Center','CC BY 2.0',BY+'by/2.0/',W+'Alpheus_heterochaelis_%28I0651%29_%2813048410675%29.jpg','Shown whole. The species from the bubble studies'),
(4,'Axolotl',"Nasreddine Nas'h",'CC BY-SA 4.0',BY+'by-sa/4.0/',W+'Ambystoma_mexicanum_photo.jpg','Cropped'),
(3,'Wood frog','Ontley','CC BY-SA 3.0',BY+'by-sa/3.0/',W+'Wood_frog.JPG','Cropped. Not frozen'),
(2,'Immortal jellyfish','Dr. Karen J. Osborn, Smithsonian','CC0 1.0','https://creativecommons.org/publicdomain/zero/1.0/',W+'Turritopsisdohrnii.jpeg','Cropped'),
(1,'Tardigrade','Schokraie et al., 2012, PLoS ONE','CC BY 2.5',BY+'by/2.5/','https://doi.org/10.1371/journal.pone.0045682','Electron microscope picture, cropped')]
src=re.findall(r'https?://\S+',open('../sp/out/description.md').read().split('SOURCES')[1])
src=[s if '0306-4565' not in s else 'https://doi.org/10.1016/0306-4565(92)90064-M' for s in src]
d='''One animal freezes much of its body water and thaws back to life. One can start its life again. And one came back alive from open space. We count down ten animals with powers that sound impossible, and explain how each one really works.

Which power would you choose? Tell us in the comments.

CHAPTERS
0:00 Impossible, but real
'''+''.join(f'{f(OFF+end(i)+1.02)} #{n} {s}\n' for n,i,s in C)+f'{f(OFF+end(167)+1.02)} Which power would you choose?\n'
d+='\nThe drawings are simplified illustrations. The photos marked REAL PHOTO are real.\n\nPHOTOS (cropped to fit, except #9 and #5; the cropped BY-SA photos are shared under the same licence)\n'
lic={}
for n,a,m,l,u,p,x in P:d+=f'#{n} {m}, {l}: {p}\n';lic[l]=u
d+='Licences: '+', '.join(u for l,u in lic.items() if l!='public domain')+'\n\nSOURCES\n'
sh=lambda s:s.replace('https://','').replace('www.','').replace('pmc.ncbi.nlm.nih.gov/articles/','PMC:').rstrip('/')
pm=[re.search(r'PMC\d+',s)[0] for s in src if 'pmc.ncbi' in s];pu=[re.search(r'\d+',s.split('nih.gov/')[1])[0] for s in src if 'pubmed' in s]
d+='\n'.join('https://pmc.ncbi.nlm.nih.gov/articles/'+x for x in pm)+'\n'+'\n'.join('https://pubmed.ncbi.nlm.nih.gov/'+x for x in pu)+'\n'+'\n'.join(s.rstrip('/') for s in src if 'ncbi' not in s)+'\n\n#Top10 #Animals #Science'
open('desc.txt','w').write(d);assert len(d)<5000,len(d)
res=lambda s:s
open('description.md','w').write('# YouTube: ready to copy\n\n## Title\n\n10 Animals With Real-Life Superpowers\n\n## Description\n\n```text\n'+d+'\n```\n\n## Files\n\n- Video: `video-v2.mp4`\n- Thumbnail: `thumbnail-v1.jpg` (the approved one)\n- English subtitles: `video-v2.srt`\n')
open('credits.md','w').write('# Photo credits\n\nEvery photo was opened and checked for species, maker and licence before it went into the video. All of them may be used for free, also on a channel with ads. The maker and licence are on screen and in the YouTube description.\n\n| Nr | Animal | Maker | Licence | Source | Note |\n|---|---|---|---|---|---|\n'+''.join(f'| {n} | {a} | {m} | [{l}]({u}) | [page]({p}) | {x} |\n' for n,a,m,l,u,p,x in P)+'''
**Changed since the approved plan**

- **Bombardier beetle:** the planned photo on Wikimedia Commons is labelled *Pheropsophus jessoensis*, but it was taken in India and its markings do not match the species in the toad test. It is replaced by a photo from the researcher who did that test. The PeerJ paper is CC BY 4.0 and names Shinji Sugiura as the photographer.
- **Tokay gecko:** only the lower photo of the pair is used, so only its photographer is named on screen.

**Font:** Barlow Condensed (SIL Open Font License). Drawings, music and sound effects were made for this video.
''')
def cut(x):
    if len(x)<=80:return [x]
    W=[i for i,c in enumerate(x) if c==' ' and 18<i<len(x)-18];b=min(W,key=lambda i:abs(i-len(x)/2)-(22 if x[i-1] in ',:;' else 9 if x[i+1:].split(' ')[0] in('and','that','which','because','to','for','of','with','if') else 0))
    return cut(x[:b])+cut(x[b+1:])
o=[];n=0;ts=lambda t:'%02d:%02d:%02d,%03d'%(t//3600,t//60%60,t%60,round(t%1*1000)%1000)
for q in J:
    L=cut(q['text']);tot=sum(map(len,L));t=q['start']+OFF
    for s in L:e=t+(q['end']-q['start'])*len(s)/tot;n+=1;o.append(f'{n}\n{ts(t)} --> {ts(e)}\n'+'\n'.join(textwrap.wrap(s,44))+'\n');t=e
open('video-v2.srt','w').write('\n'.join(o));print(len(d),n,max(len(x.split('\n'))-3 for x in o))
