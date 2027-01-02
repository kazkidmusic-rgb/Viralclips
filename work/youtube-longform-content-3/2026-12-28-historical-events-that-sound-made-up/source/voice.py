"""one section per process: v_<i>.npy + json; then join"""
import re,json,sys,numpy as np,soundfile as sf
SAY={'Leland':'lˈiːlənd','Cheshire':'tʃˈɛʃɚ','Blackfriars':'blˈækfɹaɪɚz','Thames':'tˈɛmz','emus':'ˈiːmjuːz','emu':'ˈiːmjuː','Pearce':'pˈɪɹs','Sherr':'ʃˈɛɹ','E. N.':'ˈiː ˈɛn','6788X':'sˈɪks sˈɛvən ˈeɪt ˈeɪt ˈɛks','Dennysville':'dˈɛnizvɪl','Albany':'ˈɔːlbəni','Tambora':'tæmbˈoːɹə','Skylab':'skˈaɪlæb','Esperance':'ˈɛspɚɹəns','Mona Lisa':'mˈoʊnə lˈiːsə','Louvre':'lˈuːvɹə','Vincenzo':'vɪntʃˈɛntsoʊ','Peruggia':'pɛɹˈuːdʒə','Alfredo':'ælfɹˈeɪdoʊ','Geri':'dʒˈɛɹi','Cutlar':'kˈʌtlɚ','San Juan':'sˌæn wˈɑːn','Baynes':'bˈeɪnz','Geoffrey':'dʒˈɛfɹi','glazier':'ɡlˈeɪʒɚ'}
YR={'1,230':'twelve hundred and thirty','2,845':'two thousand eight hundred and forty-five','2.3 million':'two point three million',"New Year's Day, 1802":"New Year's Day, eighteen oh two"}
YR.update({str(y):w for y,w in ((1801,'eighteen oh one'),(1814,'eighteen fourteen'),(1932,'nineteen thirty-two'),(1836,'eighteen thirty-six'),(1837,'eighteen thirty-seven'),(1847,'eighteen forty-seven'),(1816,'eighteen sixteen'),(1979,'nineteen seventy-nine'),(1973,'nineteen seventy-three'),(2009,'two thousand nine'),(1911,'nineteen eleven'),(1913,'nineteen thirteen'),(1914,'nineteen fourteen'),(1919,'nineteen nineteen'),(1925,'nineteen twenty-five'),(1859,'eighteen fifty-nine'),(1872,'eighteen seventy-two'))})
rx=re.compile('('+'|'.join(sorted(map(re.escape,SAY),key=len,reverse=True))+')(?![a-z])');SR=24000
txt=open('nar.txt').read();secs=re.split(r'^\[(.+?)\]\s*$',txt,flags=re.M)[1:];S=list(zip(secs[::2],secs[1::2]))
def rec(ix):
    from kokoro_onnx import Kokoro
    import onnxruntime as o
    K=Kokoro('../m/k.onnx','../m/v.bin')
    for i in ix:
        out=[]
        for ip,p in enumerate(q.strip() for q in S[i][1].strip().split('\n\n')):
            for s in re.split(r'(?<=[.?!])(?<!\bE\.)(?<!\bN\.)\s+',p.replace('\n',' ')):
                ph=''
                z=s
                for a,b in YR.items():z=z.replace(a,b)
                for q in rx.split(z):
                    if q in SAY:ph=ph.rstrip()+' '+SAY[q]
                    elif q.strip():x=K.tokenizer.phonemize(q,'en-us').strip();ph+=('' if x[:1] in ",.?!'" or not ph else ' ')+x
                x=K.create(ph.strip(),voice='am_michael',speed=.92,is_phonemes=True)[0];e=np.where(np.abs(x)>.012)[0];out.append((ip,s,x[max(0,e[0]-600):e[-1]+1400],ph))
        import pickle;pickle.dump(out,open(f'v_{i}.pkl','wb'));print(i,S[i][0],len(out),flush=True)
PAUSE={0:.2,2:.5,3:1.6,4:.4,5:1.,8:.6,12:.8,15:.3,17:.4,19:.6,23:.2,25:1.5,27:.5,33:.3,34:1.,36:.3,38:.5,39:.4,41:.4,42:.3,46:.5,49:1.,50:.5,56:.5,60:1.,62:.3,65:1.2,69:.4,72:.3,76:.5,77:1.3,79:.6,80:.4,82:.9,84:2.6,85:1.,93:1.2,95:.5,97:1.2,99:.5,106:.4,109:1.2,111:.8,112:.5,115:.5,120:.4,121:.3,124:2.2,126:.3,127:.9,128:1.8,131:.5,134:1.5,138:.5,145:.2,149:1.,150:.3,153:.9,154:1.1,155:2.4,156:2.4,158:.8,159:3.,164:.3,167:.3}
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
