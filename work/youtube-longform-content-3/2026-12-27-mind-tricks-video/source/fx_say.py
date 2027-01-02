import pickle,numpy as np
from kokoro_onnx import Kokoro
K=Kokoro('../m/k.onnx','../m/v.bin');n=0
W={12:('sˈɛpɹət','sˈɛpɚɹˌeɪt'),85:('wˈɜːdz jˈuːs','wˈɜːdz jˈuːz')}
for i in range(12):
    L=pickle.load(open(f'v_{i}.pkl','rb'));ch=0
    for j,(ip,s,x,ph) in enumerate(L):
        if n in W:
            p=ph.replace(*W[n]);assert p!=ph;y=K.create(p,voice='am_michael',speed=.92,is_phonemes=True)[0];e=np.where(np.abs(y)>.012)[0];L[j]=(ip,s,y[max(0,e[0]-600):e[-1]+1400],p);ch=1;print(n,s,len(x)/24000,len(L[j][2])/24000)
        n+=1
    if ch:pickle.dump(L,open(f'v_{i}.pkl','wb'))
