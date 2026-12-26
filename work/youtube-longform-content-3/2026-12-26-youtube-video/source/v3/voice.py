import numpy as np,soundfile as sf,json
from kokoro_onnx import Kokoro
k=Kokoro('../m/k.onnx','../m/v.bin')
L=["One octopus, one diver, ten different styles. Which one is yours?","One. Animated film.","Two. Clay.","Three. Felt puppets.","Four. Paper.","Five. Flat cartoon.","Six. Comic book.","Seven. Blocks.","Eight. Oil painting.","Nine. Glowing deep sea.","Ten. Nature documentary."]
T=[]
for i,x in enumerate(L):
    a,_=k.create(x,voice='am_michael',speed=.92,lang='en-us');q=np.where(abs(a)>.01)[0];a=a[max(0,q[0]-300):q[-1]+1500];sf.write(f'../s10/v{i}.wav',a,24000);T.append(round(len(a)/24000,2))
json.dump(dict(L=L,T=T),open('../s10/voice.json','w'));print(T)
