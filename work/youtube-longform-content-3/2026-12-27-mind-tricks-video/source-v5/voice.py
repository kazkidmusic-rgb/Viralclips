"""one section per process: v_<i>.npy + json; then join"""
import re,json,sys,numpy as np,soundfile as sf
SAY={'Stroop':'stɹˈuːp','Top10Flipbook':'tˈɑːp tˈɛn flˈɪpbʊk','Tenaya':'tənˈaɪə','Zion':'zˈaɪən','Edilberto':'ˌɛdɪlbˈɛɹtoʊ','Lopez':'lˈoʊpɛz','Rosenthal':'ɹˈoʊzənθˌɔːl','Rainier':'ɹənˈɪɹ','Sol Duc':'sˈɑːl dˈʌk','Jerren':'dʒˈɛɹən','Denali':'dənˈɑːli','Laemmle':'lˈɛmli','Mawson':'mˈɔːsən','Shackleton':'ʃˈækəltən','NPS':'ˌɛnpˌiːˈɛs','4:36':'fˈɔːɹ θˈɜːɾi sˈɪks'}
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
PAUSE={0:.15,2:3.8,3:.1,4:.7,5:.2,6:.2,8:6.2,9:.2,10:.3,12:2.4,14:.2,15:.1,16:7.6,17:.3,20:.1,21:7.6,22:.5,24:.2,26:.7,27:.8,28:.6,30:.2,31:.3,32:7.4,33:3.4,34:.9,35:3.8,36:1.,37:3.,38:.5,39:.6,40:.7,41:7.2,42:1.3,44:.9,45:4.2,47:.3,48:2.4,49:.3,52:11.6,53:1.4,54:.4,56:.3,57:.3,58:.3,59:.3,60:.5,63:.2,64:19.4,65:7.2,66:.8,68:.6,71:.3,72:.5,73:.3,74:1.2,75:.3,76:.6,77:.6,78:.8,79:19.4,80:.6,82:.2,85:.7,87:3.6,89:.3,91:17.4,92:7.4,93:.4,94:.4,95:.6,97:.6,100:2.4,103:19.4,104:.7,105:3.6,106:.6,109:.6,110:.3,112:.5,114:19.4,115:2.6,116:.4,118:.6,121:.5,122:.5,125:.2,126:.4,127:.5,128:19.4,129:.3,130:2.8,131:.6,132:.4,133:.6,135:2.,137:14.,138:.4,141:.4,144:.5,145:.7,146:.7,147:.6,148:2.6,149:.5}
def join():
    import pickle;o=[];T=0.;J=[]
    def sil(d):
        nonlocal T
        o.append(np.zeros(int(round(d*SR))));T+=len(o[-1])/SR
    sil(.6)
    for i,(n,_) in enumerate(S):
        L=pickle.load(open(f'v_{i}.pkl','rb'))
        if i:sil(2.8)
        for j,(ip,s,x,ph) in enumerate(L):
            J.append(dict(sec=n,par=ip,text=s,start=round(T+600/SR,3),end=round(T+(len(x)-1400)/SR,3)));o.append(x);T+=len(x)/SR;_p=PAUSE.get(len(J)-1,0);sil(.38+(_p if _p>2 else _p*.55))
            if j+1==len(L) or L[j+1][0]!=ip:sil(.55)
    sil(2.);sf.write('vo.wav',np.concatenate(o),SR);json.dump(J,open('vo.json','w'),indent=0,ensure_ascii=False);print(T/60,'min',len(J))
if __name__=='__main__':join() if sys.argv[1]=='join' else rec(map(int,sys.argv[1].split(',')))
