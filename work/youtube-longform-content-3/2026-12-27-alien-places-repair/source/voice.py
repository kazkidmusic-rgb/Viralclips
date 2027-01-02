"""whole narration: one wav per sentence group, joined with pauses; times to vo.json"""
import re,json,os,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
SAY={'Türkiye':'tˈʊɹkijə','Bisti':'bˈɪstaɪ','Wadi Rum':'wˈɑːdi ɹˈʌm','Landmannalaugar':'lˈændmənəlˌɔɪɡɑːɹ','Pamukkale':'pəmˌʊkəlˈeɪ','Hierapolis':'hˌaɪɹˈæpəlɪs','Lençóis Maranhenses':'lˌɛnsˈɔɪs mˌæɹənjˈɛnsɪs','Wulingyuan':'wˌuːlɪŋjuːˈɛn','Deadvlei':'dˈɛdflˌeɪ','Socotra':'səkˈoʊtɹə','Salar de Uyuni':'səlˈɑːɹ deɪ uːjˈuːni','Uyuni':'uːjˈuːni','rhyolite':'ɹˈaɪəlˌaɪt','Top10Flipbook':'tˈɑːp tˈɛn flˈɪpbʊk','hoodoos':'hˈuːduːz'}
rx=re.compile('('+'|'.join(sorted(map(re.escape,SAY),key=len,reverse=True))+')')
K=Kokoro('../m/k.onnx','../m/v.bin');SR=24000
def say(t):
    ph=''
    for q in rx.split(t):
        if q in SAY:ph=ph.rstrip()+' '+SAY[q]+('' if 0 else '')
        elif q.strip():
            x=K.tokenizer.phonemize(q,'en-us').strip();ph+=('' if x[:1] in ",.?!'" or not ph else ' ')+x
    return K.create(ph.strip(),voice='am_michael',speed=.92,is_phonemes=True)[0]
txt=open('../th/narration.md').read();secs=re.split(r'^\[(.+?)\]\s*$',txt,flags=re.M)[1:]
out=[];T=0.;J=[]
def sil(d):
    global T
    out.append(np.zeros(int(d*SR)));T+=len(out[-1])/SR
sil(.6)
for name,body in zip(secs[::2],secs[1::2]):
    if name!='Opening':sil(3.0)
    pars=[p.strip() for p in body.strip().split('\n\n')]
    for ip,p in enumerate(pars):
        S=re.split(r'(?<=[.?!])\s+',p.replace('\n',' '))
        for s in S:
            x=say(s);e=np.abs(x)>.012;i=np.where(e)[0];x=x[max(0,i[0]-600):i[-1]+1400]
            J.append(dict(sec=name,par=ip,text=s,start=round(T+600/SR,3),end=round(T+(len(x)-1400)/SR,3)));out.append(x);T+=len(x)/SR;sil(.34)
        sil(.42)
sil(2.0);y=np.concatenate(out);sf.write('vo.wav',y,SR);json.dump(J,open('vo.json','w'),indent=0,ensure_ascii=False);print(len(y)/SR/60,'min')
