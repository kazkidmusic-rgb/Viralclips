"""flashes in the FINISHED video, all frames, after the W3C definition (WCAG 2.3.1). A flash is a pair of opposite luminance changes of 10% or more, the darker one below .80
(red: from or to a saturated red). Counted for every point of a 128x72 picture, or wider: flash.py <video> <width>; a flash counts when, in the same second, at least a quarter of some 341x256 window
of a 1024x768 view had that many. Moving edges are counted too, so this is on the strict side."""
import subprocess,numpy as np,json,sys
V=sys.argv[1];w,h=int(sys.argv[2]) if len(sys.argv)>2 else 128,int(sys.argv[2])*9//16 if len(sys.argv)>2 else 72;SG=[float(x) for x in sys.argv[3].split(',')] if len(sys.argv)>3 else None
p=subprocess.Popen(['ffmpeg','-v','error']+(['-ss',str(SG[0]),'-t',str(SG[1])] if SG else [])+['-i',V,'-vf',f'scale={w}:{h}:flags=area','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
lin=lambda c:np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4);ww,wh=round(w/3),round(h*4/9)
def win(M):
    S=np.pad(M.astype(np.float32).cumsum(0).cumsum(1),((1,0),(1,0)));return ((S[wh:,ww:]-S[:-wh,ww:]-S[wh:,:-ww]+S[:-wh,:-ww])/(ww*wh)).max()
class C:
    def __init__(s,x):s.e=x.copy();s.d=np.zeros((h,w),int);s.H=[];s.r=[]
    def step(s,x,ok):
        q=x-s.e;g=np.sign(q).astype(int);o=ok(q,s.e)&(g!=s.d);m=(g==s.d)&(q!=0);s.d=np.where(o,g,s.d);s.e=np.where(o|m,x,s.e);s.H.append(o);s.H=s.H[-24:];K=np.sum(s.H,0)//2;k=0
        while K.max()>k and win(K>=k+1)>=.25:k+=1
        s.r.append(k)
A=B=None
while True:
    b=p.stdout.read(w*h*3)
    if len(b)<w*h*3:break
    c=lin(np.frombuffer(b,np.uint8).reshape(h,w,3)/255.);L=c@np.array([.2126,.7152,.0722]);sr=(c[...,0]/np.maximum(c.sum(-1),1e-6)>=.8)&(c[...,0]>.02);R=np.maximum(0,(c[...,0]-c[...,1]-c[...,2])*320)
    if A is None:A,B=C(L),C(R);ps=sr
    A.step(L,lambda q,e:(np.abs(q)>=.1)&(np.minimum(L,e)<.8));B.step(R,lambda q,e:(np.abs(q)>20)&(sr|ps));ps=sr
if SG:json.dump(dict(start=round(SG[0]*24),g=A.r,r=B.r),open(f'fl_{w}_{int(SG[0])}.json','w'));raise SystemExit
S=json.load(open('mt.json'))['scenes'];o=dict(frames=len(A.r),limit='at most 3 flashes in any second',**{n:dict(most=max(x.r),at_seconds=round(int(np.argmax(x.r))/24,1)) for n,x in(('general',A),('red',B))},by_scene={k:[max(A.r[a:b]),max(B.r[a:b])] for k,(a,b) in S.items() if max(A.r[a:b])+max(B.r[a:b])})
json.dump(o,open('flash.json','w'),indent=1);print(o)
