import json,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro('m/k.onnx','m/v.bin')
# (scene, text, gap after)
L=[(1,"My daughter draws the same man every night.",.6),
(2,"On Monday, he stood at the edge of the woods.",.4),
(3,"On Tuesday, he was at our gate.",.4),
(4,"On Wednesday, he was at our front door.",.55),
(5,"I told her, he isn't real.",.35),
(5,"She said: he told me you'd say that.",.75),
(6,"Last night's drawing was her own bedroom.",.45),
(6,"She was in it, fast asleep.",.5),
(7,"But it was drawn from inside the wardrobe.",.9),
(8,"I asked her why she drew it.",.45),
(8,"She whispered: I didn't.",0)]
sr=24000;out=[np.zeros(int(.12*sr))];t=.12;T=[]
for sc,x,g in L:
    a,_=k.create(x,voice='af_heart',speed=.93 if sc!=8 else .86,lang='en-us')
    i=np.where(abs(a)>.01)[0];a=a[max(0,i[0]-400):i[-1]+1500]
    T.append(dict(scene=sc,text=x,start=round(t,3),end=round(t+len(a)/sr,3)))
    out+=[a,np.zeros(int(g*sr))];t+=len(a)/sr+g
v=np.concatenate(out);sf.write('out/voice.wav',v,sr);json.dump(T,open('out/t.json','w'),indent=0)
for q in T:print(q)
