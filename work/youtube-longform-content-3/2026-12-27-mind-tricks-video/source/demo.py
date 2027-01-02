"""two extra voices for trick 10 and one syllable for trick 5 (the same recording is used every time)"""
import numpy as np,soundfile as sf,re
from kokoro_onnx import Kokoro
K=Kokoro('../m/k.onnx','../m/v.bin')
def cut(x):e=np.where(np.abs(x)>.012)[0];return x[max(0,e[0]-300):e[-1]+1200]
L='A red kite climbs above the quiet harbor. The children wave from the pier, and a small dog runs along the water.'
R='My neighbor bakes fresh bread every Monday. By nine, the whole street smells of cinnamon, and people start to smile.'
for f,t,v,s in(('dl',L,'af_heart',1.),('dr',R,'bm_george',1.)):
    x=cut(K.create(t,voice=v,speed=s,lang='en-us')[0]);print(f,len(x)/24000);sf.write(f+'.wav',x,24000)
for i,p in enumerate(('bˈɑː','bˈɑ','bˈɑː.')):x=cut(K.create(p,voice='af_heart',speed=.9,is_phonemes=True)[0]);print('ba',i,len(x)/24000,abs(x).max());sf.write(f'ba{i}.wav',x,24000)
