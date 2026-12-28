import json,re,textwrap
OFF=3.25;J=json.load(open('vo.json'));end=lambda i:J[i]['end']
C=[(10,7,'The shelf'),(9,18,'The tiny outfit'),(8,30,'The worst wheel'),(7,42,'The cable in the sleeve'),(6,51,'Nothing holding it up'),(5,62,'The ship'),(4,76,'The long shoes'),(3,89,'The tail'),(2,99,'The swing'),(1,116,'The thing with four legs')]
f=lambda t:'%d:%02d'%(int(t)//60,int(t)%60)
PH=json.load(open('photos/cards.json'))['cards'];X=json.load(open('chosen.json'))
d="""Something with four legs, a long tail and a mouth that opens. It isn't alive, and it isn't a robot. Somebody got a patent for what's inside.

Ten real patents. Each time you see one piece first, and you get three seconds to guess what it's for. Tell us your worst guess in the comments.

CHAPTERS
0:00 What's inside?
"""+''.join(f'{f(__import__('math').ceil(OFF+end(i)+1.6))} #{n} {s}\n' for n,i,s in C)+f'{f(__import__('math').ceil(OFF+J[142]["start"]))} Which one fooled you?\n'
d+='\nThe people and the drawings are our own and simplified. A patent doesn\'t mean something was ever made, sold or worked well, and we don\'t say anything about whether a patent is still in force. The claims of the swing patent were cancelled in 2003. The voice is computer-made.\n\nPHOTOS AND ONE HISTORICAL PRINT (only cropped and resized)\n'
lic={}
for n in range(10,0,-1):q=PH[str(n)];u,x=X[str(n)];d+=f"#{n} {q['maker']}, {q['licence']}: {q['source']}"+'\n';u and lic.setdefault(q['licence'],u)
d+='#5 is a photochrom print from about 1890 to 1900: https://www.loc.gov/pictures/item/2002708357/\n'
d+='Cropped photos keep their own licence. Licences: '+', '.join(lic.values())+'\n\nSOURCES\n'
S=['#10 George W. Miller, US 3,944,112 (1976): https://patents.google.com/patent/US3944112A/en','#9 渡辺一史 and 渡辺美奈, JP 7557140 B2 (2024): https://patents.google.com/patent/JP7557140B2/en','#8 Glen T. Whitney, George Hart, Cindy Lawrence, Timothy Nissen and Chenteh Kenneth Fan, US 9,472,120 (2016): https://patents.google.com/patent/US9472120B1/en','#8 Museum of Mathematics: https://momath.org/sqwt/','#7 Peter Dilworth and Max Bogue, US 8,758,074 (2014): https://patents.google.com/patent/US8758074B2/en','#6 Lanny S. Smoot and Gary W. Schnuckle, US 8,258,663 (2012): https://patents.google.com/patent/US8258663B2/en','#5 Neilson Burgess, US 736,360 (1903): https://patents.google.com/patent/US736360A/en','#4 James Warren Demint, US 7,607,959 (2009): https://patents.google.com/patent/US7607959B2/en','#3 Steve Mann, US 10,582,875 (2020): https://patents.google.com/patent/US10582875B2/en','#2 Steven Olson, US 6,368,227 (2002), claims cancelled 2003: https://patentimages.storage.googleapis.com/35/cc/ad/d84ed0bb6e955e/US6368227.pdf','#1 Kazuya Kanemaru and Akemi Kozuka, US 8,727,898 (2014): https://patents.google.com/patent/US8727898B2/en']
d+='\n'.join(S)+'\n\n#Top10 #Inventions #Patents'
assert len(d)<5000 and '<' not in d,len(d);open('desc.txt','w').write(d)
open('description.md','w').write('# YouTube: ready to copy\n\n## Title\n\n10 Real Patents That Sound Completely Made Up\n\n## Description\n\n```text\n'+d+'\n```\n\n## Files\n\n- Video: `video-v4.mp4`\n- Thumbnail: `thumbnail-v1.jpg`\n- English subtitles: `video-v4.srt`\n')
open('credits.md','w').write('# Photo credits\n\nNine photos and one historical print (number 5). Every picture was opened and checked for the maker and the licence before it went into the video. All of them may be used for free, also on a channel with ads. On screen it says what each photo shows. Maker and licence are on screen and in the YouTube description.\n\n| Nr | Maker | Licence | Source | What it shows |\n|---|---|---|---|---|\n'+''.join(f"| {n} | {PH[str(n)]['maker']} | {'['+PH[str(n)]['licence']+']('+X[str(n)][0]+')' if X[str(n)][0] else PH[str(n)]['licence']} | [page]({PH[str(n)]['source'].split(' ')[0]}) | {X[str(n)][1]} |\n" for n,_,_ in C)+'\n**Font:** Barlow Condensed (SIL Open Font License). Drawings, music and sound effects were made for this video.\n')
def cut(x):
    if len(x)<=80:return [x]
    W=[i for i,c in enumerate(x) if c==' ' and 18<i<len(x)-18];b=min(W,key=lambda i:abs(i-len(x)/2)-(22 if x[i-1] in ',:;' else 9 if x[i+1:].split(' ')[0] in('and','that','which','because','to','for','of','with','if') else 0))
    return cut(x[:b])+cut(x[b+1:])
o=[];n=0;ts=lambda t:'%02d:%02d:%02d,%03d'%(t//3600,t//60%60,t%60,round(t%1*1000)%1000)
for q in J:
    L=cut(q['text']);tot=sum(map(len,L));t=q['start']+OFF
    for s in L:e=t+(q['end']-q['start'])*len(s)/tot;n+=1;o.append(f'{n}\n{ts(t)} --> {ts(e)}\n'+'\n'.join(textwrap.wrap(s,44))+'\n');t=e
open('video-v4.srt','w').write('\n'.join(o));print(len(d),n,max(len(x.split('\n'))-3 for x in o))
