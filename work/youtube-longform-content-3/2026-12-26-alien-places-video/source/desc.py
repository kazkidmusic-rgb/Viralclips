import json,kit,re,os
M=json.load(open('meta.json'));M+= [tuple(json.load(open('soc.json')))] if os.path.exists('soc.json') else [];M.sort(key=lambda m:-m[0])
NAME={10:'Bisti/De-Na-Zin, New Mexico, USA',9:'Wadi Rum, Jordan',8:'Landmannalaugar, Iceland',7:'Pamukkale, Türkiye',6:'Grand Prismatic Spring, Wyoming, USA',5:'Lençóis Maranhenses, Brazil',4:'Wulingyuan, China',3:'Deadvlei, Namibia',2:'Socotra, Yemen',1:'Salar de Uyuni, Bolivia'}
OFF_=3.25   # length of the opening
f=lambda t:'%d:%02d'%(int(t)//60,int(t)%60)
q=open('../th/research.md').read();src=[]
for n in range(10,0,-1):
    row=[l for l in q.split('\n') if l.startswith(f'| {n} |')][0];src.append((n,[u for u in re.findall(r'\]\((https?://[^)]+)\)',row) if 'forvo' not in u]))
o='''# YouTube: ready to copy

## Title

10 Real Places That Look Like Another Planet

## Description

No spaceship. No special effects. Just Earth. We count down ten real places that look like they belong on another planet, and explain how each one got that way.

Which one would you put at number one? Tell us in the comments.

CHAPTERS
0:00 Earth or space?
'''
o+=''.join(f"{f(OFF_+(20.75 if n==10 else kit.card(n)))} #{n} {NAME[n]}\n" for n in range(10,0,-1))
o+='\nThe drawings are simplified illustrations. The photos marked REAL PHOTO are real.\n\nPHOTOS (number cards: cropped to fit; no other changes)\n'
o+=''.join(f'#{m[0]} "{m[3]}" by {m[2]}, {m[4]} ({m[5]})\n{m[6]}\n'+('https://commons.wikimedia.org/wiki/File:Dracaena_cinnabari_111803110.jpg\n' if m[0]==2 else '')+('The cropped version of this photo is shared under the same licence, CC BY-SA 2.0.\n' if m[0]==4 else '') for m in M)
o+='#1, mirror photo (shown whole, not cropped): "Salar Di Uyuni - panoramio" by sconstantine, CC BY-SA 3.0 (https://creativecommons.org/licenses/by-sa/3.0)\nhttps://commons.wikimedia.org/wiki/File:Salar_Di_Uyuni_-_panoramio.jpg\n'
o+='\nSOURCES\n'+''.join(f"#{n} "+'\n'.join(u)+'\n' for n,u in src)
o+='\n#Top10 #Earth #Nature\n\n## Files\n\n- Video: `video-v3.mp4`\n- Thumbnail: `thumbnail-v1.jpg` (1280 × 720)\n- English subtitles: `video-v3.srt`\n'
open('description.md','w').write(o)
c='# Photo credits\n\nTen photos come from Wikimedia Commons through the Google Landmarks Dataset v2; maker and licence come from the attribution list of that dataset. Number 2 comes from the iNaturalist Open Data set, which lists the maker, the licence (CC-BY) and the coordinates (12.4716, 54.0124, on Socotra). The Commons and iNaturalist pages themselves could not be opened from the build machine. Each number-card photo is cropped to fit its card; the maker and licence are shown on screen and in the YouTube description.\n\n| Nr | File | Title | Maker | Licence | Source |\n|---|---|---|---|---|---|\n'+''.join(f'| {m[0]} | `{m[0]:02d}-{m[1]}.jpg` | {m[3]} | {m[2]} | [{m[4]}]({m[5]}) | [page]({m[6]}) |\n' for m in M)+'| 1, mirror | `01b-uyuni-mirror.jpg` | Salar Di Uyuni - panoramio | sconstantine | [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0) | [page](https://commons.wikimedia.org/wiki/File:Salar_Di_Uyuni_-_panoramio.jpg) |\n\nThe mirror photo is shown whole. The Socotra photo is also on [Commons](https://commons.wikimedia.org/wiki/File:Dracaena_cinnabari_111803110.jpg).\n'
open('credits.md','w').write(c);d=o.split('## Description')[1].split('## Files')[0].strip();print(len(d),'characters');print(o[:5200])
