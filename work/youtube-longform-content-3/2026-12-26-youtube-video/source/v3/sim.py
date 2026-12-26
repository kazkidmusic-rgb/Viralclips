# real motion for one 5 s shot: jet-swimming octopus + kicking diver, soft parts simulated in water, hard parts rigid
import numpy as np
FPS=24;D=5.0;SUB=20;dt=1/FPS/SUB;WARM=2.6
nz=lambda v:v/(np.linalg.norm(v,axis=-1,keepdims=True)+1e-9)
def rotv(v,k,a):
    a=np.asarray(a)[...,None];return v*np.cos(a)+np.cross(k,v)*np.sin(a)+k*(k*v).sum(-1,keepdims=True)*(1-np.cos(a))
class Chains:
    """soft chains in water: high drag sideways, low drag along, bending stiffness fading to the tip"""
    def __init__(s,root,dirs,L,N,k0,k1,cn,ct,buoy=0.):
        s.N=N;s.l=L/(N-1);s.p=root[:,None]+dirs[:,None]*(np.arange(N)[None,:,None]*s.l[:,None,None] if np.ndim(L) else np.arange(N)[None,:,None]*s.l);s.v=np.zeros_like(s.p);u=np.linspace(0,1,N);s.k=(k0*(1-u)**1.5+k1);s.cn,s.ct,s.b=cn,ct,buoy
        s.l=np.broadcast_to(np.asarray(s.l),(len(root),)).copy()
    def step(s,root,rdir,curl_axis,curv,dt,flow):
        # thin soft things in water hardly coast: they stay where the water is, and are pulled along, bent by their own stiffness
        p=s.p;T=nz(np.gradient(p,axis=1));f=np.broadcast_to(flow+np.array([0,0,s.b]),p.shape);al=(s.v*T).sum(-1,keepdims=True)*T
        q=p+dt*(f+.25*(s.v-al)*np.exp(-s.cn*dt*20)+.45*al);q[:,0]=root;d=rdir
        for i in range(1,s.N):
            dw=nz(rotv(d,curl_axis,curv[:,i]*s.l));e=q[:,i]-q[:,i-1];e=nz(e);e=nz(e+(dw-e)*min(1,s.k[i]*dt))
            c=np.clip((e*d).sum(-1,keepdims=True),-1,1);mx=s.mx;o=nz(e-d*c);e=np.where(c<np.cos(mx),d*np.cos(mx)+o*np.sin(mx),e);d=e;q[:,i]=q[:,i-1]+d*s.l[:,None]
        # even out sharp corners
        g=q[:,1:-1]+.0025*(q[:,:-2]+q[:,2:]-2*q[:,1:-1]);q[:,1:-1]=g
        for i in range(1,s.N):q[:,i]=q[:,i-1]+nz(q[:,i]-q[:,i-1])*s.l[:,None]
        s.v=(q-p)/dt*.9;s.p=q
    mx=.30
def sm(x):x=np.clip(x,0,1);return x*x*(3-2*x)
def run():
    P=1.7;A0=nz(np.array([.58,-.10,.81]));pos=np.array([-2.55,0,-2.35]);vel=A0*.5;ax=A0.copy()
    th=np.arange(8)*np.pi/4+np.pi/8;rng=np.random.default_rng(4);ph=rng.uniform(0,6.28,8);LA=2.65*rng.uniform(.9,1.08,8);LA[(np.sin(th)<-.3)]*=.92
    def fr(a):e1=nz(np.cross([0,1,0],a));return e1,np.cross(a,e1)
    def base(pos,a):
        e1,e2=fr(a);rad=np.cos(th)[:,None]*e1+np.sin(th)[:,None]*e2;return pos-a*.20+rad*.225,rad
    b,rad=base(pos,ax);arms=Chains(b,nz(-ax+rad*.5),LA,26,14,4.2,7.,1.1)
    # diver
    dp=np.array([-4.55,2.3,-.55]);dd=nz(np.array([.93,-.06,.27]));dv=dd*.62
    def dfr(d):r=nz(np.cross(d,[0,0,1.]));return r,np.cross(r,d)   # right, up(back side)
    NH=46;g=np.arange(NH);z=1-(g+.5)/NH*1.15;az=g*2.39996;sc=np.stack([np.sqrt(np.clip(1-z*z,0,1))*np.cos(az),np.sqrt(np.clip(1-z*z,0,1))*np.sin(az),z],1)
    def headf(dp,d):
        r,u=dfr(d);h=nz(d*.62+u*.55);f=nz(d*.8-u*.42);f=nz(f-h*(f@h));s_=np.cross(f,h);return dp+d*.50+u*.10,h,f,s_   # centre, crown, face, side
    def hroot(dp,d):
        c,h,f,s_=headf(dp,d);q=sc[:,2:3]*h+sc[:,0:1]*f*.9+sc[:,1:2]*s_;q=nz(q-f*np.clip((q@f)[:,None]-.35,0,9));return c+q*.205,q
    hr,hd=hroot(dp,dd);hair=Chains(hr,hd,.34*rng.uniform(.7,1.15,NH),9,8,2.0,8,2.0,.05);fins=None;t=-WARM;O=[];con=0;bl=[]
    def leg(t):
        w=2*np.pi*1.15;out=[]
        for s in(0,np.pi):
            hip=.30*np.sin(w*t+s);knee=.32+.30*np.sin(w*t+s-1.1);ank=.45*np.sin(w*t+s-2.0)+.1;out.append((hip,knee,ank))
        return out
    n=0;tot=int((D+WARM)*FPS)*SUB;keep=int(WARM*FPS)*SUB
    for k in range(tot+1):
        t=k*dt-WARM;x=(t/P)%1;c=sm(x/.17)*(1-sm((x-.2)/.62));dc=(sm((x+.002)/.17)*(1-sm((x-.198)/.62))-c)/.002/P
        th_=max(0,dc)*.62;wob=nz(A0+np.array([.07*np.sin(t*.9),.05*np.sin(t*.7+1),0]));ax=nz(ax+(wob-ax)*dt*2)
        vel=vel+dt*(ax*th_-vel*.85*(1+.5*np.linalg.norm(vel))+np.array([0,0,-.05]));pos=pos+dt*vel
        if k==keep:                                              # shot starts here: shift everything into frame
            of=np.array([-1.05,0,-.95])-pos;pos=pos+of;arms.p+=of;o2=np.array([-2.75,1.25,.42])-dp;dp=dp+o2;hair.p+=o2
        b,rad=base(pos,ax);sp=.36+.62*sm((x-.25)/.55)*(1-sm((x-.93)/.07));sp=np.full(8,sp)*(1+.15*np.sin(ph));rd=nz(-ax*np.cos(sp)[:,None]+rad*np.sin(sp)[:,None]);ca=nz(np.cross(np.broadcast_to(-ax,rad.shape),rad))
        u=np.linspace(0,1,26);cv=(4.0*u[None]**1.7*(1+.35*np.sin(ph)[:,None])*(1-.55*c)+1.1*np.sin(2*np.pi*(.42*t-.9*u[None])+ph[:,None])*u[None]-.10*(1-c)*(u[None]<.4))
        flow=np.array([.03*np.sin(t*.8),0,.02*np.sin(t*1.1)]);arms.step(b,rd,ca,cv,dt,flow)
        w=2*np.pi*1.15;dv=dv+dt*(dd*(.33+.12*np.sin(2*w*t))-dv*.8);dp=dp+dt*dv;d2=nz(dd+np.array([0,0,.035*np.sin(w*t*.5)]));hr,hd=hroot(dp,d2)
        r,up=dfr(d2);hdv=nz(hd*.6-d2*.75);hair.step(hr,hdv,nz(np.cross(hdv,d2)+1e-6),np.zeros((NH,9)),dt,flow)
        if k>=keep and (k-keep)%SUB==0 and len(O)<int(D*FPS):
            e1,e2=fr(ax);h=headf(dp,d2);O.append(dict(t=t,pos=pos.copy(),ax=ax.copy(),e1=e1,e2=e2,c=c,arms=arms.p.copy(),rad=rad.copy(),dp=dp.copy(),dd=d2.copy(),dr=r,du=up,legs=np.array(leg(t)),hair=hair.p.copy(),hd=np.array(h),vel=vel.copy()))
    return {q:np.array([o[q] for o in O]) for q in O[0]}
if __name__=='__main__':
    S=run();np.savez('sim.npz',**S);print({k:v.shape for k,v in S.items()});print('octo path',S['pos'][0].round(2),S['pos'][60].round(2),S['pos'][-1].round(2));print('diver',S['dp'][0].round(2),S['dp'][-1].round(2),'speed',np.linalg.norm(S['vel'],axis=1)[::12].round(2))
    print('arm stretch',abs(np.linalg.norm(np.diff(S['arms'],axis=2),axis=-1).sum(-1)[0]-np.linalg.norm(np.diff(S['arms'],axis=2),axis=-1).sum(-1)[-1]).max())
    import cv2
    im=np.full((900,1600,3),255,np.uint8)
    for j,f in enumerate((0,12,24,36,48,60,72,84)):
        o=np.array([(j%4)*400+200,(j//4)*450+225]);C=S['pos'][f]*.85;P=lambda p:tuple(int(v) for v in o+np.array([(p[0]-C[0])*62,-(p[2]-C[2])*62]))
        for a in S['arms'][f]:cv2.polylines(im,[np.array([P(p) for p in a])],False,(40,90,230),3,cv2.LINE_AA)
        cv2.circle(im,P(S['pos'][f]+S['ax'][f]*.45),int(28*(1-.2*S['c'][f])),(60,120,250),-1)
        for a in S['hair'][f]:cv2.polylines(im,[np.array([P(p) for p in a])],False,(60,60,0),2)
        cv2.line(im,P(S['dp'][f]-S['dd'][f]*.4),P(S['dp'][f]+S['dd'][f]*.3),(200,120,0),14)
    cv2.imwrite('sim.png',im)
