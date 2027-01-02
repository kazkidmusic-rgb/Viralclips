import pickle,json,re,subprocess,numpy as np,soundfile as sf,voice2 as V
from kokoro_onnx import Kokoro
OLD='bˈeɪtʃɪmoʊ';NEW='bˈeɪtʃaɪmoʊ';SR=24000;K=Kokoro('../m/k.onnx','../m/v.bin');vo,_=sf.read('vo.wav');J=json.load(open('vo.json'))
for i,ip,g in V.paras():
    hit=[(k,n) for k,(n,q) in enumerate(g) if OLD in q[3]]
    if not hit:continue
    ph=' '.join(q[3].strip() for _,q in g).replace(OLD,NEW);assert len(ph)<505;x=K.create(ph,voice='am_michael',speed=V.SPEED,is_phonemes=True)[0].astype(float);e=np.where(np.abs(x)>.012)[0];x=x[max(0,e[0]-500):e[-1]+1200]
    B=V.split(x,[len(q[2]) for _,q in g],g[0][0]);c=[0]+[(a+b)//2 for a,b in B]+[len(x)]
    for k,n in hit:
        assert 'Baychimo' in J[n]['text'];s=500 if k==0 else B[k-1][1];f=len(x)-1200 if k==len(g)-1 else B[k][0];y=x[max(0,s-480):f+960];a=int(J[n]['start']*SR);b=int(J[n]['end']*SR);r=(f-s)/(b-a);sf.write('t.wav',y,SR);subprocess.run(['ffmpeg','-v','error','-y','-i','t.wav','-af',f'atempo={r:.5f}','t2.wav'],check=True);z,_=sf.read('t2.wav')
        old=vo[a:b];z=z*np.sqrt((old**2).mean()/(z**2).mean());w=np.minimum(1,np.arange(len(z))/240);z=z*w*w[::-1];p=a-480;vo[a-700:b+1000]=0;vo[p:p+len(z)]+=z;print(n,'tempo',round(r,4),len(z)/SR,(b-a)/SR,'gap before',round(J[n]['start']-J[n-1]['end'],2),'after',round(J[n+1]['start']-J[n]['end'],2))
sf.write('vo_new.wav',vo,SR)
