"""version 3: short pauses after some sentences, so every text on screen can be read. Reads vo2.*, writes vo.*"""
import json,soundfile as sf,numpy as np
G={26:.5,36:.5,44:1.3,48:.6,51:.4,56:.7,57:.3,60:.4,61:.7,72:.4,73:.8,74:.9,88:1.4,89:1.0,91:.5,92:.2,93:1.3,95:1.2,96:.9,99:.6,103:1.2,107:1.7,109:1.2,117:1.6,121:1.4,122:.3,124:1.0,126:.9,127:.3,135:.3,138:1.7,139:1.0,143:.6,147:1.3,148:.6,157:1.4,164:1.5,166:.5,170:6.,171:1.2}
q=json.load(open('vo2.json'));y,sr=sf.read('vo2.wav');o=[];p=0;S=0.
for i,r in enumerate(q):
    e=r['end'];r['start']=round(r['start']+S,3);r['end']=round(e+S,3)
    if i in G:
        k=int((e+.17)*sr);assert abs(y[k-1500:k+1500]).max()<.004,(i,abs(y[k-1500:k+1500]).max());o+=[y[p:k],np.zeros(int(round(G[i]*sr)))];p=k;S+=G[i]
o.append(y[p:]);sf.write('vo.wav',np.concatenate(o),sr);json.dump(q,open('vo.json','w'),indent=0,ensure_ascii=False);print('added',round(S,2),'END',631.2+S)
