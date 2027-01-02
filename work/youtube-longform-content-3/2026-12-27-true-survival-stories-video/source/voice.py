"""one section per process: v_<i>.npy + json; then join"""
import re,json,sys,numpy as np,soundfile as sf
SAY={'Top10Flipbook':'tˈɑːp tˈɛn flˈɪpbʊk','Tenaya':'tənˈaɪə','Zion':'zˈaɪən','Edilberto':'ˌɛdɪlbˈɛɹtoʊ','Lopez':'lˈoʊpɛz','Rosenthal':'ɹˈoʊzənθˌɔːl','Rainier':'ɹənˈɪɹ','Sol Duc':'sˈɑːl dˈʌk','Jerren':'dʒˈɛɹən','Denali':'dənˈɑːli','Laemmle':'lˈɛmli','Mawson':'mˈɔːsən','Shackleton':'ʃˈækəltən','NPS':'ˌɛnpˌiːˈɛs','4:36':'fˈɔːɹ θˈɜːɾi sˈɪks'}
rx=re.compile('('+'|'.join(sorted(map(re.escape,SAY),key=len,reverse=True))+')');SR=24000
txt=open('nar.txt').read();secs=re.split(r'^\[(.+?)\]\s*$',txt,flags=re.M)[1:];S=list(zip(secs[::2],secs[1::2]))
def rec(ix):
    from kokoro_onnx import Kokoro
    import onnxruntime as o
    K=Kokoro('../m/k.onnx','../m/v.bin')
    for i in ix:
        out=[]
        for ip,p in enumerate(q.strip() for q in S[i][1].strip().split('\n\n')):
            for s in re.split(r'(?<=[.?!])\s+',p.replace('\n',' ')):
                ph=''
                for q in rx.split(s):
                    if q in SAY:ph=ph.rstrip()+' '+SAY[q]
                    elif q.strip():x=K.tokenizer.phonemize(q,'en-us').strip();x=x.replace('koʊˈɔːɹdᵻnət','koʊˈɔːɹdᵻnˌeɪt') if 'had to coordinate' in s else x;x=x.replace('sˈʌmɚɹi ɹˈɛkɚdz','sˈʌmɚɹi ɹᵻkˈɔːɹdz');ph+=('' if x[:1] in ",.?!'" or not ph else ' ')+x
                x=K.create(ph.strip(),voice='am_michael',speed=.92,is_phonemes=True)[0];e=np.where(np.abs(x)>.012)[0];out.append((ip,s,x[max(0,e[0]-600):e[-1]+1400],ph))
        import pickle;pickle.dump(out,open(f'v_{i}.pkl','wb'));print(i,S[i][0],len(out),flush=True)
PAUSE={0:.25,1:.3,2:.5,3:.2,4:.35,5:.6,6:.1,8:.5,9:.35,10:.35,11:.9,12:.45,14:.5,15:.3,16:1.1,17:.3,18:.5,19:.4,20:.5,21:1.7,22:.3,23:.2,24:.9,25:.3,26:.3,27:.5,28:2.2,29:.9,30:.7,31:.4,32:.6}
def join():
    import pickle;o=[];T=0.;J=[]
    def sil(d):
        nonlocal T
        o.append(np.zeros(int(round(d*SR))));T+=len(o[-1])/SR
    sil(.6)
    for i,(n,_) in enumerate(S):
        L=pickle.load(open(f'v_{i}.pkl','rb'))
        if i:sil(3.4)
        for j,(ip,s,x,ph) in enumerate(L):
            J.append(dict(sec=n,par=ip,text=s,start=round(T+600/SR,3),end=round(T+(len(x)-1400)/SR,3)));o.append(x);T+=len(x)/SR;sil(.42+PAUSE.get(len(J)-1,0))
            if j+1==len(L) or L[j+1][0]!=ip:sil(.55)
    sil(2.);sf.write('vo2.wav',np.concatenate(o),SR);json.dump(J,open('vo2.json','w'),indent=0,ensure_ascii=False);print(T/60,'min',len(J))
if __name__=='__main__':join() if sys.argv[1]=='join' else rec(map(int,sys.argv[1].split(',')))
