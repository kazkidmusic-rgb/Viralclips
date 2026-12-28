"""whole video in pieces of 30 s (with 1 s before each) on w pixels wide; python fseg.py video w [a-b,...seconds]"""
import sys,subprocess,json,glob,os
from multiprocessing.pool import ThreadPool
V,w=sys.argv[1:3];M=json.load(open('mt.json'))['scenes']
D=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',V],capture_output=True,text=True).stdout)
L=[tuple(map(float,q.split('-'))) for q in sys.argv[3].split(',')] if len(sys.argv)>3 else [(max(0,a-1),min(D,a+30)) for a in range(0,int(D)+1,30)]
[os.remove(f) for f in glob.glob(f'fl_{w}_*.json')]
ThreadPool(4).map(lambda q:subprocess.run([sys.executable,'flash.py',V,w,f'{q[0]},{q[1]-q[0]}']),L)
g={};r={}
for f in glob.glob(f'fl_{w}_*.json'):
    d=json.load(open(f))
    for i,(x,y) in enumerate(zip(d['g'],d['r'])):g[d['start']+i]=max(x,g.get(d['start']+i,0));r[d['start']+i]=max(y,r.get(d['start']+i,0))
o=dict(width=int(w),frames=len(g),most_flashes_in_a_second=max(g.values()),most_red=max(r.values()),seconds_with_2_or_more=sorted({k//24 for k,x in g.items() if x>=2}),by_scene={n:[max([g.get(k,0) for k in range(a,b)] or [0]),max([r.get(k,0) for k in range(a,b)] or [0])] for n,(a,b) in M.items()})
json.dump(o,open(f'flash-{w}.json','w'));print({k:v for k,v in o.items() if k!='by_scene'})
