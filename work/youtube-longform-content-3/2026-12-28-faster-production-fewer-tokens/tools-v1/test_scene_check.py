"""python test_scene_check.py <folder with the scratch scenes> <scenes.json> : good versions must pass, bad ones must fail, unclear ones must be 'not tested'"""
import sys,os,shutil,subprocess,tempfile,json,concurrent.futures as cf
H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H);import mk_fixture
src,man=map(os.path.abspath,sys.argv[1:3]);V=mk_fixture.versions(open(src+'/b1.py').read());M=json.load(open(man))
FNT=os.path.join(os.path.dirname(src),'fnt')
if not os.path.isdir(FNT):sys.exit('the fonts must be in '+FNT)
P,F,N='pass','FAIL','NOT TESTED'
#            version            door bench  what it is, then hand and label when one of them must fail
WANT=[('planted',       F,F,'all known faults, as in the test package','FF'),
 ('door_only',          F,P,'low cloth, reconstructed like runs 2 and 4'),
 ('bench_only',         P,F,'figure in the air, reconstructed like run 3'),
 ('good',               P,P,'everything repaired'),
 ('hand_only',          P,P,'spade next to the hand, as in the test package','FP'),
 ('hand_near',          P,P,'spade held a little to the side, still in the hand'),
 ('label_only',         P,P,'label over the newspaper, as in the test package','PF'),
 ('label_under',        P,P,'the same label, but behind the newspaper on purpose'),
 ('raised_bench',       P,P,'the other repair: bench higher, figure not moved'),
 ('strip',              P,P,'a narrow strip of cloth that nobody touches'),
 ('half_low',           F,P,'cloth less low than in the test'),
 ('children',           P,P,'the same low cloth, but small people who do fit'),
 ('small_planted',      F,F,'both faults, whole scene at 60%'),
 ('small_door',         F,P,'low cloth at 60%'),
 ('small_bench',        P,F,'figure in the air at 60%'),
 ('small_good',         P,P,'repaired, at 60%'),
 ('too_deep',           P,F,'figure sunk into the bench'),
 ('off_the_end',        P,F,'figure mostly past the end of the bench'),
 ('lifted',             P,F,'figure goes up and down, not in the list'),
 ('lifted+',            P,P,'the same lift, in the list with its reason'),
 ('front_crate',        P,P,'something stands in front on purpose'),
 ('hidden_fault',       P,F,'figure in the air behind something that hides the gap'),
 ('other_depth',        N,P,'people walk at another depth than the opening'),
 ('just_inside',        P,P,'figure 7.7% inside the bench: just within the warning level'),
 ('just_outside',       P,F,'figure 8.6% inside the bench: just past it'),
 ('small_just_inside',  P,P,'just within, at 60%'),
 ('small_just_outside', P,F,'just past it, at 60%'),
 ('sinking',            P,F,'figure slowly sinks into the bench'),
 ('both_gone',          P,N,'bench and figure both vanish halfway'),
 ('no_tools',           P,P,'spades and hands both vanish halfway','NP'),
 ('label_gone',         P,P,'the label vanishes halfway','PN'),
 ('no_mark',            P,N,'the bench has no mark')]
def one(w):
    n=w[0];d=tempfile.mkdtemp();shutil.copytree(src,d+'/s',ignore=shutil.ignore_patterns('__pycache__','*.flac','*.mp4'));shutil.copy(H+'/parts.py',d+'/s');shutil.copytree(FNT,d+'/fnt');open(d+'/s/b1.py','w').write(V[n.strip('+')]);m=json.loads(json.dumps(M))
    if n[-1]=='+':m['bury'][0]['lift']=[{'from':.55,'until':1.45,'why':'two people lift the figure','looked':'test harness, no person: control only'}]
    json.dump(m,open(d+'/m.json','w'));p=subprocess.run([sys.executable,H+'/scene_check.py',d+'/m.json'],cwd=d+'/s',env={**os.environ,'VIDEO':'test'},capture_output=True,text=True);shutil.rmtree(d)
    g=lambda q:next((l for l in p.stdout.splitlines() if q in l),'(no line) '+p.stderr[-300:])
    a,b,h,l=g(' show door'),g(' bury support'),g(' dug touch'),g(' press front');x=w[4] if len(w)>4 else 'PP';k=lambda l:next((x for x in(P,F,N) if l.startswith(x)),'?');code=1 if F in w[1:3] or 'F' in x else 2 if N in w[1:3] or 'N' in x else 0
    return w,k(a)==w[1] and k(b)==w[2] and (k(h)[0]+k(l)[0]).upper()==x and p.returncode==code,k(a),k(b),p.returncode,a,b,h,l
with cf.ThreadPoolExecutor(4) as X:R=list(X.map(one,WANT))
bad=0
for w,ok,a,b,c,la,lb,lh,ll in R:
    bad+=not ok;print(f"{'ok   ' if ok else 'WRONG'} {w[0]:14} door {a:10} bench {b:10} hand {lh[:4]} label {ll[:4]} exit {c}  {w[3]}")
    for l in(la,lb,lh,ll):l.startswith(P) or print('        '+l)
# the list itself: everything that is unclear must give "not tested" and never exit code 0. Only plan() and the list are tried here, on the good version
d=tempfile.mkdtemp();shutil.copytree(src,d+'/s',ignore=shutil.ignore_patterns('__pycache__','*.flac','*.mp4'));shutil.copy(H+'/parts.py',d+'/s');shutil.copytree(FNT,d+'/fnt');open(d+'/s/b1.py','w').write(V['good']);os.chdir(d+'/s');os.environ['VIDEO']='test';sys.path.insert(0,d+'/s')
import io,contextlib,copy,scene_check as sc
for q in('support','door','touch','front'):setattr(sc,q,lambda k,r,ts:([],'(not measured in this part)'))          # the measuring itself was tested above
lift=lambda **k:lambda m:m['bury'][0].update(lift=[{**dict(**{'from':.5,'until':1.},why='two people lift it',looked='somebody, stills at 18.5 s'),**k}])
def drop(s,k):return lambda m:m[s][0].pop(k)
def put(s,**k):return lambda m:m[s][0].update({q.strip('_'):v for q,v in k.items()})
L=[('the list as it is',lambda m:None,.1,0),('a planned lift, complete',lift(),.1,0),('lift without a reason',lift(why=''),.1,2),('lift with only spaces as a reason',lift(why='          '),.1,2),('lift that nobody looked at',lift(looked=''),.1,2),('lift past the end of the rule',lift(until=2.4),.1,2),('lift that ends before it starts',lift(until=.2),.1,2),('lift over the whole rule',lift(**{'from':0,'until':2.}),.1,2),
 ('no "from"',drop('show','from'),.1,2),('no "until"',drop('show','until'),.1,2),('no person to measure with',drop('bury','person'),.1,2),('empty interval',put('show',until=0),.1,2),('interval past the end of the scene',put('show',until=9),.1,2),('"until" is not a number',put('show',until=float('nan')),.1,2),('unknown rule',put('show',rule='doors'),.1,2),
 ('scene without a rule',lambda m:m.update(show=[]),.1,2),('scene not in the list',lambda m:m.pop('show'),.1,2),('no rule, without a reason',lambda m:m.update(show=dict(none='',looked='somebody, all stills')),.1,2),('no rule, and nobody looked',lambda m:m.update(show=dict(none='nothing to measure')),.1,2),('scene that does not exist',lambda m:m.update(shop=m['show']),.1,2),
 ('step 0',lambda m:None,0.,2),('step below 0',lambda m:None,-.1,2),('step not a number',lambda m:None,float('nan'),2),('step infinite',lambda m:None,float('inf'),2),('step too coarse',lambda m:None,.5,2)]
for n,f,st,want in L:
    m=copy.deepcopy(M);f(m);json.dump(m,open('m.json','w'));b=io.StringIO()
    with contextlib.redirect_stdout(b):c=sc.check('m.json',st)
    bad+=c!=want;print(f"{'ok   ' if c==want else 'WRONG'} list: {n}: exit {c}");[print('        '+l) for l in b.getvalue().splitlines() if l.startswith('NOT')]
# a mark must not change the picture
def shots(src_):
    p=subprocess.run([sys.executable,'-c','import run,skia,hashlib,sys\nfor T in (4,7,9,11,12.7,14.5,15.5,17,34,36,40):\n    s=skia.Surface(1920,1080);run.frame(int(T*24),s.getCanvas());print(hashlib.sha256(s.makeImageSnapshot().tobytes()).hexdigest())'],cwd=src_,capture_output=True,text=True);return p.stdout.split()
open('b1.py','w').write(V['planted']);x=shots(d+'/s');shutil.copy(src+'/b1.py','b1.py');y=shots(d+'/s');ok=x==y and len(x)==11;bad+=not ok;print('ok   ' if ok else 'WRONG','11 pictures are the same with and without marks')
shutil.rmtree(d);t=len(R)+len(L)+1;print(f'{t-bad} of {t} as expected');sys.exit(bool(bad))
