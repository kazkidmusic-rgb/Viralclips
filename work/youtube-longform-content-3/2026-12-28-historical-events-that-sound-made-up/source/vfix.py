"""version 3 of the voice: three sentences in metric units, and the pause that had landed inside "work" goes back to between the sentences.
Everything after each sentence stays at the same time, so pictures and music elsewhere do not move."""
import json,re,pickle,numpy as np,soundfile as sf,sys,os
import voice as V
SR=24000;J=json.load(open('v2src/vo.json'));a,_=sf.read('v2src/vo.wav');a=a.astype(float)
V.YR['560']='five hundred sixty';V.YR['133']='a hundred thirty-three';V.YR['38']='thirty-eight';V.YR['8.7 million']='eight point seven million'
def ph(s):
    global K
    o=''
    for x,y in V.YR.items():s=s.replace(x,y)
    for q in V.rx.split(s):
        if q in V.SAY:o=o.rstrip()+' '+V.SAY[q]
        elif q.strip():
            x=K.tokenizer.phonemize(q,'en-us').strip();o+=('' if x[:1] in ",.?!'" or not o else ' ')+x
    return o.strip()
from kokoro_onnx import Kokoro
K=Kokoro('../m/k.onnx','../m/v.bin')
NEW={7:"Jefferson later wrote that it had weighed about 560 kilograms in August.",8:"By his figures, it was about 133 centimeters across and 38 thick.",68:"The steel tank stood about fifteen meters tall and held some 8.7 million liters of molasses."}
def say(s,sp):
    x=K.create(ph(s),voice='am_michael',speed=sp,is_phonemes=True)[0].astype(float);e=np.where(np.abs(x)>.012)[0];return x[max(0,e[0]-500):e[-1]+1200]
for i,s in NEW.items():
    q=J[i];
    if i==7:J[8]['start']+=.1
    room=(J[i+1]['start']-q['start']);old=q['end']-q['start']
    for sp in(.92,.94,.95):
        x=say(s,sp);d=(len(x)-1700)/SR
        if d<=room-.45:break
    print(i,'old',round(old,2),'new',round(d,2),'speed',sp,'pause after',round(room-d,2),'(was',round(J[i+1]['start']-q['end'],2),')',ph(s))
    lv=lambda z:np.sqrt((z[abs(z)>.02]**2).mean());x*=lv(a[int(q['start']*SR):int(q['end']*SR)])/lv(x)
    A=int(q['start']*SR)-500;B=int(J[i+1]['start']*SR)-500;f=np.ones(len(x));f[:240]=np.linspace(0,1,240);f[-700:]=np.linspace(1,0,700);y=np.zeros(B-A);y[:len(x)]=(x*f)[:B-A];a[A:B]=y;q['text']=s;q['end']=round(q['start']+d,3)
# "The work": take the extra silence out of the word and put it in the pause before it
z=lambda t:int(t*SR);w0,w1=z(224.80),z(225.75);n=120;e=np.array([np.abs(a[k:k+n]).max() for k in range(w0,w1,n)]);print('zero stretch',[(round((w0+k*n)/SR,3)) for k in range(len(e)) if e[k]<1e-9][:1],[(round((w0+k*n)/SR,3)) for k in range(len(e)) if e[k]<1e-9][-1:])
s0=s1=z(225.30)
while a[s0-1]==0.:s0-=1
while a[s1]==0.:s1+=1
L=s1-s0;print('silence put inside the word:',round(L/SR,3),'s at video',round(s0/SR+3.25,2))
p=z(224.40);assert np.abs(a[p-600:p+600]).max()<.004,np.abs(a[p-600:p+600]).max()
a=np.concatenate([a[:p],np.zeros(L),a[p:s0],a[s1:]])
J[34]['end']=round(224.13,3);J[35]['start']=round(224.84+L/SR,3)
# share the pause evenly: 0.17 s from before "The work" to after "1847."
h=int(.17*SR);p=int(224.40*SR);q=int(227.80*SR);assert np.abs(a[p:p+h]).max()<.004 and np.abs(a[q-600:q+600]).max()<.004
a=np.concatenate([a[:p],a[p+h:q],np.zeros(h),a[q:]]);J[35]['start']=round(J[35]['start']-.17,3);J[35]['end']=round(J[35]['end']-.17,3)
sf.write('vo.wav',a,SR);json.dump(J,open('vo.json','w'),indent=0,ensure_ascii=False);print(len(a)/SR)
