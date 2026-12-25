import json,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro('../m/k.onnx','../m/v.bin')
a,b=.93,.86 # the demo video's two speeds: telling, and whispering
L=[("Every Christmas Eve, a little girl heard someone walking on the roof.",a,.45),
("Her parents told her it was Santa.",a,.5),
("But this year, she decided to stay awake.",a,.7),
("At exactly midnight, she heard footsteps coming down the chimney.",a,.6),
("Then she heard her mother's voice, whisper from downstairs.",a,.5),
("Sweetheart... come down. Santa brought you something.",b,.7),
("The little girl opened her bedroom door.",a,.4),
("But just as she stepped into the hallway, her mother grabbed her from behind, and pulled her back inside.",a,.45),
("Her mother was shaking.",a,.4),
("Whatever you do, don't go downstairs. That's not me.",b,.6),
("They locked the door, and stayed silent.",a,.9),
("Then, from the other side of the door, her mother's voice spoke again.",a,.5),
("Honey... who are you talking to?",b,.9),
("The little girl looked up at her mother.",a,.5),
("Her mother smiled.",a,.5),
("And whispered:",a,.35),
("She's getting better at this every year.",b,.9),
("That was when the girl realized,",a,.6),
("the woman holding her hand, had never been her mother.",a,0)]
sr=24000;t=.1;out=[np.zeros(int(t*sr))];T=[]
for x,s,g in L:
    v,_=k.create(x,voice='af_heart',speed=s,lang='en-us');i=np.where(abs(v)>.01)[0];v=v[max(0,i[0]-400):i[-1]+1500]
    T.append(dict(text=x,start=round(t,3),end=round(t+len(v)/sr,3)));out+=[v,np.zeros(int(g*sr))];t+=len(v)/sr+g
sf.write('out/voice.wav',np.concatenate(out),sr);json.dump(T,open('out/t.json','w'),indent=0)
for i,q in enumerate(T):print(i,q['start'],q['end'],q['text'][:44])
