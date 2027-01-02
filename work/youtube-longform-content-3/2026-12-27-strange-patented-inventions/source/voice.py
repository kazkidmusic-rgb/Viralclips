"""one section per process: v_<i>.npy + json; then join"""
import re,json,sys,numpy as np,soundfile as sf
SAY={'Kazuya':'kɑːzˈuːjə','Kanemaru':'kˌɑːnɛmˈɑːɹuː','Akemi':'ɑːkˈɛmi','Kozuka':'koʊzˈuːkə','close it around':'klˈoʊz ɪɾ ɚɹˈaʊnd'}
YR={'1950':'nineteen fifty','1897':'eighteen ninety-seven','1912':'nineteen twelve','1909':'nineteen oh nine','1924':'nineteen twenty-four','1979':'nineteen seventy-nine','2009':'two thousand nine','2020':'twenty twenty','2024':'twenty twenty-four','2026':'twenty twenty-six'}
rx=re.compile('('+'|'.join(sorted(map(re.escape,SAY),key=len,reverse=True))+')(?![a-z])');SR=24000
txt=open('nar.txt').read();secs=re.split(r'^\[(.+?)\]\s*$',txt,flags=re.M)[1:];S=list(zip(secs[::2],secs[1::2]))
def rec(ix):
    from kokoro_onnx import Kokoro
    import onnxruntime as o
    K=Kokoro('../m/k.onnx','../m/v.bin')
    for i in ix:
        out=[]
        for ip,p in enumerate(q.strip() for q in S[i][1].strip().split('\n\n')):
            for s in re.split(r'(?<=[.?!])(?<!St\.)(?<!\bA\.)(?<!\bB\.)\s+',p.replace('\n',' ')):
                ph=''
                z=s
                for a,b in YR.items():z=z.replace(a,b)
                for q in rx.split(z):
                    if q in SAY:ph=ph.rstrip()+' '+SAY[q]
                    elif q.strip():x=K.tokenizer.phonemize(q,'en-us').strip();x=x.replace('koʊˈɔːɹdᵻnət','koʊˈɔːɹdᵻnˌeɪt') if 'had to coordinate' in s else x;x=x.replace('sˈʌmɚɹi ɹˈɛkɚdz','sˈʌmɚɹi ɹᵻkˈɔːɹdz');x=x.replace('ɹˈɛkɚd ðə kˈɑːn','ɹᵻkˈɔːɹd ðə kˈɑːn').replace('nˈæsɐ ɹˈɛkɚdz','nˈæsɐ ɹᵻkˈɔːɹdz');ph+=('' if x[:1] in ",.?!'" or not ph else ' ')+x
                x=K.create(ph.strip(),voice='am_michael',speed=.92,is_phonemes=True)[0];e=np.where(np.abs(x)>.012)[0];out.append((ip,s,x[max(0,e[0]-600):e[-1]+1400],ph))
        import pickle;pickle.dump(out,open(f'v_{i}.pkl','wb'));print(i,S[i][0],len(out),flush=True)
PAUSE={0: 0.3, 1: 0.4, 3: 0.2, 4: 0.7, 6: 0.3, 7: 0.5, 8: 0.3, 10: 2.7, 11: 1.2, 13: 1.2, 14: 1.6, 16: 1.2, 17: 0.2, 19: 0.5, 20: 0.5, 21: 0.4, 22: 2.7, 23: 0.8, 24: 1.2, 26: 0.8, 28: 0.8, 29: 2.6, 30: 0.6, 31: 0.5, 32: 1.6, 33: 2.7, 34: 1.4, 36: 1.4, 37: 1.2, 38: 1.8, 40: 0.8, 41: 1.4, 42: 1.0, 43: 0.5, 44: 0.5, 45: 2.7, 46: 1.6, 47: 0.4, 48: 0.9, 49: 1.8, 50: 1.4, 51: 1.0, 52: 0.5, 53: 0.3, 54: 2.7, 55: 1.4, 56: 0.3, 58: 1.0, 59: 0.6, 61: 1.6, 62: 1.2, 63: 0.5, 64: 0.8, 65: 2.7, 66: 1.6, 68: 1.0, 69: 1.0, 70: 1.4, 72: 1.0, 73: 0.3, 74: 1.0, 76: 1.0, 77: 0.4, 78: 2.7, 79: 1.0, 80: 0.4, 82: 0.3, 83: 1.6, 85: 0.5, 86: 0.9, 87: 1.5, 88: 0.9, 89: 1.5, 90: 0.5, 91: 0.3, 92: 2.7, 93: 1.4, 94: 0.4, 95: 0.6, 96: 1.4, 97: 1.6, 99: 0.8, 100: 0.4, 101: 0.3, 102: 0.3, 103: 2.7, 104: 1.4, 105: 0.9, 106: 1.6, 107: 0.6, 109: 0.9, 110: 1.2, 111: 0.5, 112: 0.7, 113: 0.5, 115: 1.0, 116: 1.4, 117: 0.4, 118: 0.8, 119: 0.4, 120: 2.9, 121: 2.4, 122: 0.8, 123: 0.9, 124: 1.0, 126: 1.2, 127: 0.2, 128: 1.5, 129: 1.2, 130: 0.2, 131: 1.0, 132: 1.2, 133: 0.6, 134: 0.6, 135: 1.2, 136: 0.4, 137: 1.8, 138: 2.2, 139: 0.6, 140: 0.5, 141: 0.8, 142: 0.6, 143: 0.3}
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
