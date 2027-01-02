import json,numpy as np,soundfile as sf,sys
from kokoro_onnx import Kokoro
# script.json: [text, "tell" or "whisper", pause after]. Same voice and speeds as the demo video.
k=Kokoro(sys.argv[1]+'/k.onnx',sys.argv[1]+'/v.bin');L=json.load(open('src/script.json'))
# sounds the voice gets wrong by itself: 'boy', and names
FIX=json.load(open('src/names.json'))
def fix(p):
    for a,b in FIX.items():p=p.replace(a,b)
    return p
sr=24000;t=.1;out=[np.zeros(int(t*sr))];T=[]
for x,m,g in L:
    p=fix(k.tokenizer.phonemize(x,'en-us'));v,_=k.create(p,voice='af_heart',speed=.93 if m=='tell' else .86,is_phonemes=True);i=np.where(abs(v)>.01)[0];v=v[max(0,i[0]-400):i[-1]+1500]
    T.append(dict(text=x,start=round(t,3),end=round(t+len(v)/sr,3)));out+=[v,np.zeros(int(g*sr))];t+=len(v)/sr+g
sf.write('out/voice.wav',np.concatenate(out),sr);json.dump(T,open('out/t.json','w'),indent=0)
for i,q in enumerate(T):print(i,q['start'],q['end'],q['text'][:44])
