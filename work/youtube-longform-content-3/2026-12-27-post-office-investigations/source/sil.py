import soundfile as sf
x,sr=sf.read('m4.wav');x=abs(x).max(1);h=sr//10;e=x[:len(x)//h*h].reshape(-1,h).max(1);a=None
for i,z in enumerate(e<.012):
    if z and a is None:a=i
    if not z and a is not None:
        if i-a>5:print('near silence',a/10,i/10)
        a=None
import json
J=json.load(open('vo.json'))
for a,b in zip(J,J[1:]):
    g=b['start']-a['end']
    if g>.95:print(round(a['end']+3.25,1),round(g,2),a['text'][-40:],'|',b['text'][:30])
