import json,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro('../m/k.onnx','../m/v.bin')
L=[("Imagine buying the Eiffel Tower, only to find out the person who sold it to you never owned it.",0.36),
("In 1925, a con artist named Victor Lustig was walking through Paris.",0.20),
("He read in a newspaper that maintaining the Eiffel Tower was costing the city a fortune.",0.28),
("Then he had a ridiculous idea.",0.36),
("He pretended to be a high-ranking government official, and invited several scrap metal dealers to a secret meeting.",0.24),
("He told them the French government wanted to tear down the Eiffel Tower and sell it for scrap metal.",0.24),
("But the deal had to remain secret, because the public would be furious.",0.28),
("One dealer believed him, and paid a huge sum of money.",0.24),
("Lustig took the money and fled to Austria.",0.40),
("But here's the real twist.",0.32),
("The buyer was so embarrassed that he didn't dare report the scam to the police.",0.28),
("When Lustig found out, he decided he wasn't done yet.",0.28),
("He returned to Paris to sell the Eiffel Tower... again!",0.36),
("This time, the police were alerted.",0)]
sr=24000;t=.1;out=[np.zeros(int(t*sr))];T=[]
for x,g in L:
    a,_=k.create(x,voice='af_heart',speed=.93,lang='en-us');i=np.where(abs(a)>.01)[0];a=a[max(0,i[0]-400):i[-1]+1500]
    T.append(dict(text=x,start=round(t,3),end=round(t+len(a)/sr,3)));out+=[a,np.zeros(int(g*sr))];t+=len(a)/sr+g
sf.write('out/voice2.wav',np.concatenate(out),sr);json.dump(T,open('out/t2.json','w'),indent=0)
for i,q in enumerate(T):print(i,q['start'],q['end'],q['text'][:40])
