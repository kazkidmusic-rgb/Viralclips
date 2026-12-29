"""every measured check of one export, side by side. In the package folder:  python qa.py <video> <thumbnail> [--one-by-one]
Needs <video>.plan.json (export_plan.py): the exact file, its frames, fps and opening, taken from the source.
Each check has a pass rule and must show that it covered the whole file. One failed, missing or incomplete check fails the run (exit 1).
"look" means that a person must decide. A pass here never replaces S-605: speech recognition, subtitles, sound changes, rights, and looking and listening."""
import sys,os,re,json,shutil,hashlib,subprocess,time,math,concurrent.futures as cf
R=os.getcwd();PY=R+'/venv/bin/python';O=R+'/qa-out'
LUFS,PEAK,LRA,STEP=(-17.,-15.),-2.,8.,.5          # the limits of the brief; LRA only screens for odd jumps
def sh(c,cwd=R,env={}):p=subprocess.run(['bash','-c',c],cwd=cwd,env={**os.environ,'VIDEO':os.environ.get('VIDEO','test'),**env},capture_output=True,text=True);return p.returncode,p.stdout+p.stderr
sha=lambda f:hashlib.sha256(open(f,'rb').read()).hexdigest()
def sound(t):
    n=lambda k:float(re.search(r'^ +'+k+r': +(-?[\d.]+)',t[t.rindex('Summary:'):],re.M)[1])
    return LUFS[0]<=n('I')<=LUFS[1] and 0<=n('LRA')<=LRA and n('Peak')<=PEAK
def whole(t,N):f=re.findall(r'^frame=(\d+)$',t,re.M);return bool(f) and int(f[-1])==N and 'progress=end' in t
def noise(t):return [l for l in t.splitlines() if l.strip() and not re.match(r'^[\w.]+=',l)]
def texts(t,M,vf):return bool(re.search(r'\b2 passed',t)) and not re.search(r'\d+ (failed|skipped|flaky|did not run)',t) and M['first']==0 and M['last']==vf-1 and M['moments']==len({*range(0,vf,12),vf-1}) and M['with_text']>0
def cover(t,P,M,digest,N,D):
    n=re.search(r'^(\d+) moments with text checked',t,re.M);p=re.search(r'^none in (\d+) pictures$',t,re.M);f=re.search(r'^([\d.]+) s, (\d+) frames, ([\d.]+) fps, voice starts ([\d.]+) s',t,re.M)
    return bool(n and p and f) and digest in t and int(n[1])==M['with_text'] and 'none among the moments checked' in t and int(p[1])>=math.floor(D*4)-1 and abs(float(f[1])-D)<.02 and int(f[2])==N and float(f[3])==P['fps'] and abs(float(f[4])-P['intro_frames']/P['fps'])<.001
def sheets(t,D,d):
    n=re.search(r'^(\d+) pictures$',t,re.M);k=int(n[1]) if n else 0;F=[f'{d}/dense{i}.jpg' for i in range(math.ceil(k/55))]
    return abs(k-D/STEP)<=1 and bool(F) and all(os.path.exists(f) and os.path.getsize(f)>5000 for f in F)
def flashes(d,N):return d['frames']==N and d['width']==1920 and d['most_flashes_in_a_second']<=3 and d['most_red']<=3
def jobs(V,P,digest):
    N=P['intro_frames']+P['voice_frames'];D=N/P['fps'];vf=P['voice_frames'];q=f'"{V}"';off=P['intro_frames']/P['fps'];meta=lambda:json.load(open(O+'/box.json.meta'))
    D_=os.path.dirname(sh("node -p \"require.resolve('playwright/package.json')\" 2>/dev/null || echo /opt/node-tools/node_modules/playwright/package.json")[1].strip())
    # name: command, folder, settings, pass rule, what a person must look at
    return {'decode':(f'ffmpeg -nostdin -v error -progress - -i {q} -map 0:v -map 0:a -f null -',R,{},lambda t:whole(t,N) and not noise(t),None),
     'texts, margins, thumbnail':(f'set -o pipefail; {PY} ../qa/label_boxes.py 0:{vf} "{O}/box.json" && cd ../qa && node {D_}/cli.js test -c . media.spec.js --trace off 2>&1 | tail -8',R+'/src',dict(NODE_PATH=os.path.dirname(D_),QA_DIR=O+'/in',QA_BOXES=O+'/box.json',QA_EVID=O+'/ev',PW_OUT=O+'/pw',QA_OFFSET=str(P['intro_frames'])),lambda t:texts(t,meta(),vf),None),
     'black, still, sound':(f'ffmpeg -nostdin -nostats -progress - -i {q} -map 0:v -map 0:a -vf "blackdetect=d=0.1:pix_th=0.05,freezedetect=n=0.0008:d=2.5" -af ebur128=peak=true -f null -',R,{},lambda t:whole(t,N) and 'black_start' not in t and sound(t),r'freeze_(?:start|duration): [\d.]+'),
     'pauses, overlaps, empty':(f'{PY} ../qa/check_video.py {q} vo.json "{O}/box.json" {off}',R+'/src',{},lambda t:cover(t,P,meta(),digest,N,D),r'.*CHECK.*'),
     'flashes':(f'{PY} flash/fast.py {q} 1920 "{O}/flash.json"',R,{},lambda t:flashes(json.load(open(O+'/flash.json')),N),None),
     'pictures':(f'{PY} qa/dense.py {q} {STEP} "{O}/dense"',R,{},lambda t:sheets(t,D,O),None)}
def run(V,T,side=True,swap={}):
    shutil.rmtree(O,ignore_errors=True);[os.makedirs(O+'/'+d) for d in('in','ev')]
    try:P=json.load(open(V+'.plan.json'));assert all(P[k]>0 for k in('fps','intro_frames','voice_frames','width','height'));N=P['intro_frames']+P['voice_frames']
    except Exception as x:print(f'FAIL  no usable plan for this file: {x!r}');return 1,{}
    digest=sha(V)
    if digest!=P['sha256']:print('FAIL  this is not the file in the plan: the SHA-256 differs');return 1,{}
    try:z=json.loads(sh(f'ffprobe -v error -show_entries stream=codec_type,width,height,avg_frame_rate,duration -count_packets -show_entries stream=nb_read_packets -of json "{V}"')[1])['streams'];v,a=(next(q for q in z if q['codec_type']==k) for k in('video','audio'));got=(int(v['nb_read_packets']),v['width'],v['height'],eval(v['avg_frame_rate'],{'__builtins__':{}}) if re.fullmatch(r'\d+/\d+',v['avg_frame_rate']) else 0)
    except Exception as x:print(f'FAIL  the video can\'t be read: {x!r}');return 1,{}
    if got!=(N,P['width'],P['height'],P['fps']) or abs(float(a['duration'])-N/P['fps'])>.1:print(f'FAIL  frames, size, fps or sound length differ from the plan: {got}, sound {a["duration"]} s, plan {N} frames');return 1,{}
    print(f'file {digest}  {N} frames, {N/P["fps"]:.2f} s');shutil.copy(V,O+'/in/video-v1.mp4');shutil.copy(T,O+'/in/thumbnail-v1.jpg');J=jobs(V,P,digest);res={}
    def one(k):
        c,d,e,rule,look=J[k];c=swap.get(k,c);t0=time.time();code,t=sh(c,d,e)
        try:ok=code==0 and bool(rule(t))
        except Exception as x:ok=False;t+=f'\n(no result: {x!r})'
        open(O+'/'+re.sub(r'\W+','-',k)+'.txt','w').write(t);return k,ok,code,t,list(dict.fromkeys(re.findall(look,t))) if look else [],time.time()-t0
    G=[['texts, margins, thumbnail','pauses, overlaps, empty']]+[[k] for k in J if k not in('texts, margins, thumbnail','pauses, overlaps, empty')]          # the second one needs the text boxes of the first
    with cf.ThreadPoolExecutor(4 if side else 1) as X:
        for a in X.map(lambda ks:[one(k) for k in ks],G):
            for k,*z in a:res[k]=z
    for k in J:
        ok,code,t,look,s=res[k];print(f"{'pass' if ok else 'FAIL'}  {k}  ({s:.0f} s)");[print('      look: '+l.strip()) for l in look]
        ok or print('      '+'\n      '.join(t.strip().splitlines()[-6:]))
    same=sha(V)==digest;same or print('FAIL  the file changed during the checks')
    good=same and len(res)==len(J)==6 and all(z[0] for z in res.values());print('ALL SIX MEASURED CHECKS PASSED; the rest of S-605 still has to be done' if good else 'NOT PASSED');json.dump(dict(sha256=digest,frames=N,passed=good,checks={k:bool(res[k][0]) for k in J}),open(O+'/result.json','w'),indent=1);return 0 if good else 1,res
if __name__=='__main__':
    a=[os.path.abspath(x) for x in sys.argv[1:] if x[0]!='-'];sys.exit(run(a[0],a[1],'--one-by-one' not in sys.argv)[0])
