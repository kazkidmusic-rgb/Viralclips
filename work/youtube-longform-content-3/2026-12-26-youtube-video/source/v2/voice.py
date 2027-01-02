import sys,json,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro('../m/k.onnx','../m/v.bin');print([v for v in k.get_voices() if v[1]=='m' and v[0] in 'ab'])
L=[("What if nature had real superpowers?",.35),("Here are ten animals that seem straight out of an adventure.",.6),("Number ten. The octopus.",.4),("It has three hearts.",.35),("Two pump blood past its gills. The third sends it around the body.",.6),("Number nine. The axolotl.",.4),("This salamander can regrow a lost limb. Even the bone, and the muscle.",.6),("And the higher we climb, the stranger nature gets.",.35),("So, what could be number one?",0)]
for V in sys.argv[1:]:
    v,sp=V.split(':');t=.25;o=[np.zeros(int(t*24000))];T=[]
    for x,g in L:
        p=k.tokenizer.phonemize(x,'en-gb' if v[0]=='b' else 'en-us')
        if 'axolotl' in x:print(p)
        a,_=k.create(p,voice=v,speed=float(sp),is_phonemes=True);i=np.where(abs(a)>.01)[0];a=a[max(0,i[0]-300):i[-1]+1400];T.append(dict(text=x,start=round(t,3),end=round(t+len(a)/24000,3)));o+=[a,np.zeros(int(g*24000))];t+=len(a)/24000+g
    sf.write(f'vo_{v}.wav',np.concatenate(o),24000);json.dump(T,open(f'vo_{v}.json','w'));print(v,sp,round(t,2),[q['start'] for q in T])
