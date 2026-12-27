"""version 3 = calm version + sound effects + opening. calm version: soft pads and a few quiet piano notes, quiet nature sounds, no drums, no bells on cuts"""
import numpy as np,soundfile as sf,json,math
from scipy.signal import butter,sosfilt,resample_poly,oaconvolve
import run2,man
SR=48000;SFX_DB=-4.5;D=run2.END;N=int(SR*D);rng=np.random.default_rng(3);T0=run2.T0;SHOTS=run2.SHOTS;C_=run2.CARDS
flt=lambda x,k,*f:sosfilt(butter(2,f if len(f)>1 else f[0],k,fs=SR,output='sos'),x)
vo,_=sf.read('vo4.wav');vo=resample_poly(vo,2,1);vo=np.pad(vo,(0,max(0,N-len(vo))))[:N];vo=flt(vo,'hp',70);vo+=.25*flt(vo,'bp',90,220);vo/=abs(vo).max()
mus=np.zeros((N,2),np.float32);fx=np.zeros((N,2),np.float32);tt=np.arange(N)/SR
def put(B,t,x,g=1.,p=0.):
    i=int(t*SR)
    if i<0 or i>=N:return
    x=x[:N-i];B[i:i+len(x),0]+=(x*g*math.sqrt((1-p)/2)*1.41).astype(np.float32);B[i:i+len(x),1]+=(x*g*math.sqrt((1+p)/2)*1.41).astype(np.float32)
hz=lambda m:440*2**((m-69)/12);tm=lambda d:np.arange(int(d*SR))/SR
def pad(m,d):t=tm(d);f=hz(m);x=sum(np.sin(2*np.pi*f*q*t+i)/(1+i) for i,q in enumerate((1.,1.003,.997,2.001)));return x*np.sin(np.pi*np.clip(t/d,0,1))**.8/3
def piano(m,d=4.):t=tm(d);f=hz(m);x=sum(a*np.sin(2*np.pi*f*k*t)*np.exp(-t*(.9+.8*k)) for k,a in((1,1.),(2,.28),(3,.08)));return x*np.minimum(1,t/.02)
# one slow chord every 7 s; every place gets its own key and colour
KEY=[0,0,-3,2,-5,0,3,-2,-4,5,0];sec=lambda t:sum(t>=T0[c] for c in C_);PR=[(38,[57,62,66]),(35,[54,59,62]),(43,[55,59,62]),(45,[57,61,64])];PM=[(38,[57,60,65]),(34,[53,58,62]),(41,[53,57,60]),(43,[55,58,62])]
t=0.;k=0;ST=7.
while t<D-3:
    s=sec(t);B,C=(PM if s in(2,3,8) else PR)[k%4];q=KEY[min(s,10)]
    for i,m in enumerate(C):put(mus,t,pad(m+q,ST+3),.16,.5*(i-1))
    put(mus,t,pad(B+q,ST+3),.15)
    for i,(b,j) in enumerate(((.4,0),(2.2,2),(4.4,1)) if k%2 else ((1.2,1),(3.8,2))):put(mus,t+b,piano(C[j]+q+12),.085*rng.uniform(.8,1.1),(-.3,.3,0)[i])
    t+=ST;k+=1
mus=np.stack([flt(mus[:,c],'lp',1800) for c in(0,1)],1);ir=rng.normal(size=(int(2.6*SR),2))*np.exp(-np.arange(int(2.6*SR))/SR*2.2)[:,None];ir/=np.sqrt((ir**2).sum(0));mus=mus*.6+.6*np.stack([oaconvolve(mus[:,c],ir[:,c])[:N] for c in(0,1)],1)
# places: very quiet wind, rain, water
def env(a,b,f=1.2):return np.clip((tt-a)/f,0,1)*np.clip((b-tt)/f,0,1)
at=lambda x:max(i for i,q in enumerate(T0[:-1]) if q<=run2.M(x)+.02);sp=lambda x:(T0[at(x)],T0[at(x)+1])
wd=flt(rng.normal(size=N),'bp',180,620)*(.6+.4*np.sin(tt*.5)*np.sin(tt*.23+1));rn=flt(rng.normal(size=N),'bp',900,4500);wt=flt(rng.normal(size=N),'bp',350,1300)*(.7+.3*np.sin(tt*2.1)*np.sin(tt*3.3))
for x,g in((24.,.5),(49.7,1.),(78.5,.8),(92.,.7),(98.5,.6),(130.,.9),(142.2,.8),(210.,.9),(371.9,1.),(396.1,.8),(455.7,.8),(468.7,.7),(473.7,.7),(506.5,.9),(594.8,.6),(626.6,.4)):a,b=sp(x);fx+=(wd*env(a-.4,b+.4)*.30*g)[:,None]
for x,a0,b0,g in((49.7,.6,10.,1.),(129.95,.6,10.5,.8),(358.3,.2,5.,1.),(376.6,.2,4.6,1.),(428.5,.5,11.,.5),(600.4,.2,4.,1.),(637.9,1.8,4.,.9)):a=sp(x)[0];r=rn*env(a+a0,a+b0,.9)*.10*g;fx+=np.stack([r,np.roll(r,997)],1)
for x,g in((167.5,.6),(204.95,.6),(222.5,.7),(228.6,.9),(240.,.8),(250.,.6),(390.2,.8),(440.4,1.6),(485.4,.8),(488.7,.5),(606.2,.3)):a,b=sp(x);w=wt*env(a-.3,b+.3)*.13*g;fx+=np.stack([w,np.roll(w,1501)],1)
# soft steps, soft page
def step(wet):t=tm(.14);x=rng.normal(size=len(t));x=flt(x,'bp',*( (400,1500) if wet else (220,1000)))*np.exp(-t*(24 if wet else 38))*np.minimum(1,t/.006);return x/abs(x).max()*rng.uniform(.7,1.)
def page(d=.6):t=np.linspace(0,1,int(d*SR));x=flt(rng.normal(size=len(t)),'bp',600,3200)*np.exp(-((t-.45)/.2)**2);return x/abs(x).max()
def hush(d=1.):t=np.linspace(0,1,int(d*SR));x=flt(rng.normal(size=len(t)),'bp',250,1100)*np.sin(np.pi*t)**2;return x/abs(x).max()
ns=0;WET={0,3}|{at(x) for x in(228.6,606.2,634.5,637.9)}
for q,(a,cl) in enumerate(SHOTS):
    if q in C_ or q==2:continue
    L=T0[q+1]-a
    try:s=cl(L+.1)
    except Exception as e:print(q,e);continue
    m=getattr(s,'m',None)
    if m is None:continue
    pr=[None,None]
    for i in range(int(L*120)):
        for z in(0,1):
            n=math.floor(m.d(i/120)/man.LC+z/2)
            if pr[z] is not None and n>pr[z]:put(fx,a+i/120,step(q in WET),.050*min(1.,.4+m.s*.5),.1);ns+=1
            pr[z]=n
for i in range(8):put(fx,T0[2]+.62+i*.37,page(.32),.05)
for c in C_:put(fx,T0[c],page(),.10);put(fx,T0[c+1],page(.5),.07);put(mus,T0[c]+.45,piano(62+KEY[min(sec(T0[c]+.1),10)],5.),.16)
for x in(3.,10.6,36.9,63.,107.,109.2,238.,260.9,285.,340.,418.,445.,459.6,513.8,562.6,581.8):put(fx,run2.M(x),hush(1.2),.07)
import sfx,cues,intro,os,pickle
en=sosfilt(butter(1,2,'lp',fs=SR,output='sos'),abs(vo));duck=1/(1+5*np.clip(en,0,1))
if not os.path.exists('auto.pkl'):
    import s1,kit,pa,pb,pc;pickle.dump(sfx.auto(run2.SHOTS,T0,[s1,kit,pa,pb,pc],C_)[0],open('auto.pkl','wb'))
Cu=[(t+(.10 if n in('pop','drip','plop','thud','shutter','stamp') else .04),n,g,p,q) for t,n,g,p,q in pickle.load(open('auto.pkl','rb'))+cues.cues(T0)];Cu=[(t-(.10 if n in('pop','drip','plop','thud','shutter','stamp') else .04)+.03,n,g,p,q) for t,n,g,p,q in Cu]
sx=sfx.mix(N,Cu)
mus/=np.sqrt((mus**2).mean());vr=np.sqrt((vo[abs(vo)>.02]**2).mean());v=vo*.74;mg=.74*vr*10**(-21/20)*1.35;fade=(np.clip(tt/.8,0,1)*np.clip((D-tt)/3.,0,1))[:,None]
SG=.74*vr*10**(SFX_DB/20)/.1                       # an effect of gain 1 peaks SFX_DB relative to the voice
bg=mus*mg*duck[:,None]+fx*.42*(.6+.4*duck[:,None])+sx*SG*(.72+.28*duck[:,None]);y=v[:,None]+bg*fade;sp_=abs(vo)>.02
db=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9);ss=sx*SG
print('voice',round(db(v[sp_]),1),'background',round(db(bg[sp_]),1),'music',round(db((mus*mg*duck[:,None])[sp_]),1),'nature+steps',round(db((fx*.42)[sp_]),1),'effects',round(db(ss[sp_]),1),'cues',len(Cu),'per minute',round(len(Cu)/D*60,1))
# opening: flicking pages, stamp, rising notes, dive
O=int(intro.OFF/24*SR);I=np.zeros((N+O,2));sfx.S['page']=lambda:page(.34);sfx.LEN['page']=1.
io=sfx.mix(int(5*SR),cues.INTRO)*SG*1.4;I[:len(io)]+=io
for t,m,g in((1.05,50,.9),(1.05,62,.7),(1.3,66,.5),(1.55,69,.5),(1.8,74,.6),(2.05,78,.55),(2.12,81,.5),(2.12,74,.5)):x=piano(m,3.2)*g*mg*2.1;i=int(t*SR);I[i:i+len(x)]+=x[:,None]
w=pad(38,3.6)+.7*pad(57,3.6);I[int(.7*SR):int(.7*SR)+len(w)]+=(w*mg*1.7)[:,None]
I[O:]+=y
sf.write('sfx_only.wav',(ss/abs(ss).max()*.9).astype(np.float32),SR);y=np.tanh(I*1.02)/1.02;sf.write('mix4.wav',(y/abs(y).max()*.9).astype(np.float32),SR)
np.savez_compressed('parts.npz',v=v[::6].astype(np.float32),s=ss[::6].astype(np.float32),b=(bg-ss)[::6].astype(np.float32));print('ok')
