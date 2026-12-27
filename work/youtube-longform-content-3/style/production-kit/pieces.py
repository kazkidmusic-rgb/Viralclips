"""Makes a video out of pieces, one piece per scene, and keeps the pieces. Only what changed is made again.
  python pieces.py plan                 what would be made again, and why
  python pieces.py make <sound.wav> <out.mp4>
A piece belongs to: the scene's own code, the shared code, fonts, its time and length, the spoken sentences it looks at, its photo,
the scene before it (page turns show its last picture), the skia version and the encoder settings. Change one of these and it is made again."""
import ast,sys,os,json,hashlib,subprocess,time,shutil
from multiprocessing import Pool
VERSION=2          # raise this when the way pieces are made or kept changes; the program itself also counts (see code())
FPS=24;OFF=78;NI=96;PARTS=os.environ.get('PARTS','../parts');P='pieces';CRF=os.environ.get('CRF','21')
ENC=f'-c:v libx264 -preset slow -tune animation -crf {CRF} -maxrate 6M -bufsize 12M -g 240 -pix_fmt yuv420p -threads 1 -x264-params stitchable=1:open-gop=0 -video_track_timescale 24000'.split()
FF=subprocess.run(['ffmpeg','-version'],capture_output=True,text=True).stdout.split('\n')[0]
H=lambda *a:hashlib.sha256(repr(a).encode()).hexdigest()[:20]
rd=lambda p:open(p,'rb').read()
def code():
    """scene code per scene, and everything else"""
    import run;S=[];rest=[]
    for m in sorted(q for q in sys.modules.values() if getattr(q,'__file__',None) and os.path.dirname(os.path.abspath(q.__file__))==os.getcwd() for q in [os.path.basename(q.__file__)]):
        if m in('pieces.py','ending.py','intro.py'):continue          # intro.py only counts for the first scene; it is loaded late, so it must not change the other keys
        t=open(m).read();T=ast.parse(t)
        for n in T.body:
            g='\n'.join(t.split('\n')[(min([n.lineno]+[d.lineno for d in getattr(n,'decorator_list',[])]))-1:n.end_lineno])
            sc=isinstance(n,ast.FunctionDef) and any(isinstance(d,ast.Call) and getattr(d.func,'id','')=='shot' for d in n.decorator_list)
            cd=isinstance(n,ast.Expr) and isinstance(n.value,ast.Call) and getattr(n.value.func,'id','')=='card'
            if sc or cd:S.append((n.name if sc else 'card'+str(n.value.args[1].value),ast.dump(n) if sc else 'card'))
            else:rest.append(ast.dump(n))
    d=dict(S);assert len(d)==len(S) and set(d)==set(run.NAME),'scene names must be unique, one scene per @shot'
    return [d[n] for n in run.NAME],H(VERSION,ast.dump(ast.parse(rd('pieces.py'))),rest,FF,rd('../fnt/bcs.ttf') if os.path.exists('../fnt/bcs.ttf') else '',[ (f,H(rd('../fnt/'+f))) for f in sorted(os.listdir('../fnt')) if f.lower().endswith(('.ttf','.otf'))])
def first(k):
    import run,math;return max(0,math.ceil((run.T0[k]-1e-6)*FPS))
def last(k):
    import run;return first(k+1) if k+1<len(run.SHOTS) else round(run.END*FPS)
def static():
    """keys without the sentences"""
    import run,skia;own,rest=code();K=[]
    for k,n in enumerate(run.NAME):
        cd=json.dumps(run.CD[n[4:]],sort_keys=True) if n.startswith('card') else ''
        K.append(H(own[k],rest,run.T0[k],run.T0[k+1],cd,K[k-1] if k in run.TURN else (run.NAME[k-1].startswith('card') if k else ''),skia.__version__,ENC,k==0 and rd('intro.py')))
    return K
def said(i):
    import run;return [list.__getitem__(run.J,q) for q in i]
def content(K,M):
    """full key per scene: its own things, the sentences it uses, and for a page turn also the full key of the scene before it. None = not known yet"""
    import run;C=[]
    for k,s in enumerate(K):
        i=M.get(s);p=C[k-1] if k in run.TURN else '';C.append(None if i is None or p is None else H(s,said(i),p))
    return C
def plan():
    import run;K=static();M=json.load(open(P+'/map.json')) if os.path.exists(P+'/map.json') else {};F=[]
    for k,c in enumerate(content(K,M)):
        if run.NAME[k]=='outro':F.append(PARTS+'/logo-ending.mp4');continue
        f=f'{P}/{c}.mp4';F.append(f if c and os.path.exists(f) else None)
    return K,F
def write(path,frames):
    t=path[:-4]+f'.{os.getpid()}.tmp.mp4';q=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgba','-s','1920x1080','-r',str(FPS),'-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv',*ENC,t],stdin=subprocess.PIPE);n=0
    for im in frames:q.stdin.write(im);n+=1
    q.stdin.close();assert q.wait()==0;os.replace(t,path);return n
def pix(sf):
    import skia;return sf.toarray(colorType=skia.kRGBA_8888_ColorType).tobytes()
def one(k):
    """draw and save scene k; the first one also makes the dive out of the logo"""
    import run,skia;t0=time.time();S=static()[k];run.J.used.clear();sf=skia.Surface(1920,1080);run._c.clear();run._im.clear()
    if k==0:
        import intro;s2=skia.Surface(1920,1080)
        def own(n):run.frame(n,s2.getCanvas());return s2.makeImageSnapshot()
        def fr():
            for n in range(OFF,NI):sf.getCanvas().resetMatrix();intro.frame(sf.getCanvas(),n/FPS,own);yield pix(sf)
            for n in range(NI-OFF,last(0)):run.frame(n,sf.getCanvas());yield pix(sf)
    else:
        def fr():
            for n in range(first(k),last(k)):run.frame(n,sf.getCanvas());yield pix(sf)
    tmp=f'{P}/new{k}.mp4';n=write(tmp,fr());i=sorted(run.J.used);return k,S,i,n,time.time()-t0
def join(F,wav,out,n):
    N=['../'*0+PARTS+'/logo-intro.mp4']+F
    X={subprocess.run(['ffprobe','-v','error','-show_entries','stream=codec_name,width,height,pix_fmt,r_frame_rate,time_base,color_space,color_range,extradata_hash','-show_data_hash','md5','-of','csv',f],capture_output=True,text=True).stdout for f in N}
    assert len(X)==1,('pieces with different settings',X)
    open(P+'/list.txt','w').write(''.join(f"file '{os.path.abspath(f)}'\n" for f in N))
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',P+'/list.txt','-i',wav,'-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','144k','-af','apad','-t',f'{n/FPS:.6f}','-movflags','+faststart',out],check=True)
def make(wav,out):
    import run;os.makedirs(P,exist_ok=True);t0=time.time();K,F=plan();todo=[k for k,f in enumerate(F) if f is None];todo.sort(key=lambda k:-(last(k)-first(k)));print(len(F)-len(todo),'pieces kept,',len(todo),'to make')
    if todo:
        M=json.load(open(P+'/map.json')) if os.path.exists(P+'/map.json') else {}
        with Pool(min(4,len(todo))) as p:
            wait=set()
            for k,s,i,n,d in p.imap_unordered(one,todo,1):
                M[s]=i;wait.add(k);json.dump(M,open(P+'/map.json','w'));C=content(K,M)
                for q in [q for q in wait if C[q]]:os.replace(f'{P}/new{q}.mp4',f'{P}/{C[q]}.mp4');wait.discard(q)          # a piece gets its final name as soon as every scene it leans on is known
        assert not wait,wait
    t1=time.time();K,F=plan();assert None not in F;n=OFF+last(len(F)-1);join(F,wav,out,n)
    g=int(subprocess.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=nb_frames','-of','csv=p=0',out],capture_output=True,text=True).stdout);mb=os.path.getsize(out)/1e6
    assert g==n,(g,n);print(f'{g} frames, {mb:.1f} MB; pieces {t1-t0:.0f} s, join {time.time()-t1:.1f} s')
    if mb>99:raise SystemExit('too big for GitHub (100 MB): use a higher CRF')
def parts():
    """the ready-made logo clips; only needed again when the logo design changes"""
    import skia,intro,ending;os.makedirs(PARTS,exist_ok=True);sf=skia.Surface(1920,1080)
    def f(d,N):
        for n in range(N):sf.getCanvas().resetMatrix();d(sf.getCanvas(),n/FPS);yield pix(sf)
    write(PARTS+'/logo-intro.mp4',f(lambda c,t:intro.frame(c,t,None),OFF));write(PARTS+'/logo-ending.mp4',f(ending.draw,round(ending.LEN*FPS)))
if __name__=='__main__':
    a=sys.argv[1]
    if a=='parts':parts()
    if a=='plan':
        import run;K,F=plan();print('kept',sum(f is not None for f in F),'· again:',[run.NAME[k] for k,f in enumerate(F) if f is None])
    if a=='make':make(*sys.argv[2:4])
