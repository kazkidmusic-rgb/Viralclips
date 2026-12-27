"""sentence 1 again with the verb 'lives' (short i); everything else in the voice track stays sample for sample the same"""
import numpy as np,soundfile as sf,json,pickle
from kokoro_onnx import Kokoro
K=Kokoro('../m/k.onnx','../m/v.bin');SR=24000
old=pickle.load(open('v_0.pkl','rb'))[0];ph=old[3].replace('lˈaɪvz','lˈɪvz');assert ph!=old[3]
x=K.create(ph,voice='am_michael',speed=.92,is_phonemes=True)[0];e=np.where(np.abs(x)>.012)[0];x=x[max(0,e[0]-600):e[-1]+1400]
v,_=sf.read('v2keep/vo.wav');J=json.load(open('v2keep/vo.json'));a=int(round((J[0]['start'])*SR))-600;b=int(round(J[1]['start']*SR))-600;n=len(old[2]);print('old',n/SR,'new',len(x)/SR,'slot',(b-a)/SR,'match',np.abs(v[a:a+n]-old[2]).max())
y=v.copy();y[a:b]=0;assert len(x)<b-a-2400;y[a:a+len(x)]=x;sf.write('vo.wav',y,SR,subtype=sf.info('v2keep/vo.wav').subtype);z=sf.read('vo.wav')[0];print('changed only in',np.where(z!=v)[0][[0,-1]]/SR)
J[0]['end']=round(J[0]['start']+(len(x)-2000)/SR,3);print(J[0],J[1]['start']);json.dump(J,open('new_vo.json','w'),indent=0,ensure_ascii=False)
pickle.dump(x,open('lives.pkl','wb'));sf.write('/tmp/l_new.wav',np.concatenate([old[2],np.zeros(12000),x]),SR)
