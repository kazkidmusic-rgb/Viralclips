"""measurements for the final check of one video.
python check_video.py <video> <vo.json> <boxes.json,...> [intro seconds, 3.25]
Prints: which file was checked, pauses in the voice, texts that cover each other, and moments when the picture is nearly empty.
It cannot see whether sizes, depth or bodies are right: use dense.py and look."""
import sys,json,subprocess,collections,numpy as np
V,VO,B=sys.argv[1:4];OFF=float(sys.argv[4]) if len(sys.argv)>4 else 3.25
tc=lambda s:'%d:%04.1f'%(s//60,s%60)
import os,hashlib
for f in [V,VO]+B.split(','):
    if not os.path.exists(f) or not os.path.getsize(f):sys.exit('MISSING OR EMPTY: '+f)
pr=json.loads(subprocess.run(['ffprobe','-v','error','-select_streams','v','-count_packets','-show_entries','stream=nb_read_packets,r_frame_rate:format=duration','-of','json',V],capture_output=True,check=True).stdout)
NF=int(pr['streams'][0]['nb_read_packets']);a_,b_=map(int,pr['streams'][0]['r_frame_rate'].split('/'));FPS=a_/b_;DUR=float(pr['format']['duration'])
print(f"file {os.path.basename(V)}  sha256 {hashlib.sha256(open(V,'rb').read()).hexdigest()}\n{DUR:.2f} s, {NF} frames, {FPS:g} fps, voice starts {OFF} s into the video\n")
d=json.load(open(VO));L=[x for x in (d if isinstance(d,list) else next(v for v in d.values() if isinstance(v,list))) if x.get('start') is not None]
if len(L)<5:sys.exit('NO SENTENCES IN '+VO)
print('## Pauses in the voice track longer than 1.5 s (the kind is a guess: a person decides whether each one belongs there)')
for a,b in zip(L,L[1:]):
    g=b['start']-a['end']
    if g>1.5:
        why='number card' if a.get('sec')!=b.get('sec') else 'after a question' if a['text'].strip().endswith('?') else 'CHECK'
        print(f"{tc(a['end']+OFF)}  {g:.1f} s  {why}  after: {a['text'][-45:]}")
print('\n## Texts that cover each other')
F=collections.defaultdict(list)
for f in B.split(','):
    for k,s,n,x,y,w,h in json.load(open(f)):F[n].append((s,x,y,w,h))
if not F:sys.exit('NO TEXT BOXES: nothing was checked')
fr=sorted(F);st=12 if len(fr)>1 else 0;print(f'{len(fr)} moments with text checked, one every {st} frames or closer, from {tc(fr[0]/FPS+OFF)} to {tc(fr[-1]/FPS+OFF)}')
op={};out=[]
for n in fr:
    now=set();R=F[n]
    for i,(s,x,y,w,h) in enumerate(R):
        for (s2,x2,y2,w2,h2) in R[i+1:]:
            if s==s2 and abs(x-x2)<25 and abs(y-y2)<25:continue  # a text and its own shadow
            if min(x+w,x2+w2)-max(x,x2)>6 and min(y+h,y2+h2)-max(y,y2)>6:now.add((s,s2))
    for k in list(op):
        if k not in now or n-op[k][1]>st:out.append((*op.pop(k),k))
    for k in now:op.setdefault(k,[n,n])[1]=n
out+=[(*v,k) for k,v in op.items()]
for p,q,(a,b) in sorted(out):print(f"{tc(p/FPS+OFF)}-{tc(q/FPS+OFF)}  {a}  /  {b}")
out or print('none among the moments checked')
print('\n## Nearly empty picture for longer than 1 s (rough screen, 4 pictures a second)')
W,H=32,18;p=subprocess.run(['ffmpeg','-v','error','-i',V,'-vf',f'fps=4,scale={W}:{H}:flags=area,format=gray','-f','rawvideo','-'],capture_output=True).stdout
P=np.frombuffer(p,np.uint8).reshape(-1,H,W).astype(float).copy();P[:,:3,26:]=np.nan;m=np.nanmedian(P,axis=(1,2),keepdims=True);E=np.nanmean(np.where(np.isnan(P),np.nan,np.abs(P-m)>10),axis=(1,2));a=None;hit=0
for i,e in enumerate(list(E)+[1]):
    if e<.05 and a is None:a=i
    if e>=.05 and a is not None:
        if i-a>4 and a/4>4:print(f"{tc(a/4)}-{tc(i/4)}");hit=1
        a=None
len(P)<DUR*4-8 and sys.exit(f'ONLY {len(P)} PICTURES DECODED');hit or print(f'none in {len(P)} pictures')
