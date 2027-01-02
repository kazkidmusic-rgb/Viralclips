# The scenes were drawn on the timing in drawn-*.json; this maps the new voice's time onto it.
import json,numpy as np,soundfile as sf
o=json.load(open('src/drawn-lines.json'));n=json.load(open('out/t2.json'));t=json.load(open('src/drawn-timing.json'))
v,sr=sf.read('out/voice2.wav');q=n[12];x=v[int(q['start']*sr):int(q['end']*sr)];h=240
e=[abs(x[i:i+h]).max()<.02 for i in range(0,len(x),h)];best=(0,0);c=0
for i,b in enumerate(e):
    c=c+1 if b else 0
    if c>best[0] and 120<i<len(e)-20:best=(c,i)
A=[0];B=[0]
for i,(a,b) in enumerate(zip(o,n)):
    A.append(a['start']);B.append(b['start'])
    if i==12:A.append(a['end']-.47);B.append(b['start']+best[1]*.01)
    A.append(a['end']);B.append(b['end'])
A.append(t['dur']);B.append(round(n[-1]['end']+t['dur']-o[-1]['end'],2))
json.dump(dict(old=A,new=B),open('out/warp.json','w'));print('length',B[-1],'again',best)
