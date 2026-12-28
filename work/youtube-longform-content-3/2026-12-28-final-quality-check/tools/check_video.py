"""measurements for the final check of one video.
python check_video.py <video> <vo.json> <boxes.json,...> [intro seconds, 3.25]
Prints: pauses in the voice, texts that cover each other, and moments when the picture is nearly empty.
It cannot see whether sizes, depth or bodies are right: use dense.py and look."""
import sys,json,subprocess,collections,numpy as np
V,VO,B=sys.argv[1:4];OFF=float(sys.argv[4]) if len(sys.argv)>4 else 3.25
tc=lambda s:'%d:%04.1f'%(s//60,s%60)
d=json.load(open(VO));L=[x for x in (d if isinstance(d,list) else next(v for v in d.values() if isinstance(v,list))) if x.get('start') is not None]
print('## Pauses longer than 1.5 s: each one needs a reason')
for a,b in zip(L,L[1:]):
    g=b['start']-a['end']
    if g>1.5:
        why='number card' if a.get('sec')!=b.get('sec') else 'time to guess or look' if a['text'].strip().endswith('?') else 'CHECK'
        print(f"{tc(a['end']+OFF)}  {g:.1f} s  {why}  after: {a['text'][-45:]}")
print('\n## Texts that cover each other')
F=collections.defaultdict(list)
for f in B.split(','):
    for k,s,n,x,y,w,h in json.load(open(f)):F[n].append((s,x,y,w,h))
seen={}
for n,R in sorted(F.items()):
    for i,(s,x,y,w,h) in enumerate(R):
        for (s2,x2,y2,w2,h2) in R[i+1:]:
            o=min(x+w,x2+w2)-max(x,x2),min(y+h,y2+h2)-max(y,y2)
            if s!=s2 and o[0]>6 and o[1]>6:seen.setdefault((s,s2),[n,n])[1]=n
for (a,b),(p,q) in seen.items():print(f"{tc(p/24)}-{tc(q/24)}  {a}  /  {b}")
seen or print('none')
print('\n## Nearly empty picture for longer than 1 s')
W,H=32,18;p=subprocess.run(['ffmpeg','-v','error','-i',V,'-vf',f'fps=4,scale={W}:{H}:flags=area,format=gray','-f','rawvideo','-'],capture_output=True).stdout
P=np.frombuffer(p,np.uint8).reshape(-1,H,W).astype(float).copy();P[:,:3,26:]=np.nan;m=np.nanmedian(P,axis=(1,2),keepdims=True);E=np.nanmean(np.where(np.isnan(P),np.nan,np.abs(P-m)>10),axis=(1,2));a=None;hit=0
for i,e in enumerate(list(E)+[1]):
    if e<.05 and a is None:a=i
    if e>=.05 and a is not None:
        if i-a>4 and a/4>4:print(f"{tc(a/4)}-{tc(i/4)}");hit=1
        a=None
hit or print('none')
