"""python test_scene_check.py <folder with the scratch scenes> <scenes.json> : good versions must pass, bad ones must fail, unclear ones must be 'not tested'"""
import sys,os,shutil,subprocess,tempfile,json,concurrent.futures as cf
H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H);import mk_fixture
src,man=map(os.path.abspath,sys.argv[1:3]);V=mk_fixture.versions(open(src+'/b1.py').read());M=json.load(open(man))
P,F,N='pass','FAIL','NOT TESTED'
#            version            door bench  what it is, then hand and label when one of them must fail
WANT=[('planted',       F,F,'all known faults, as in the test package','FF'),
 ('door_only',          F,P,'low cloth, as delivered in runs 2 and 4'),
 ('bench_only',         P,F,'figure in the air, as delivered in run 3'),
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
 ('no_mark',            P,N,'the bench has no mark')]
def one(w):
    n=w[0];d=tempfile.mkdtemp();shutil.copytree(src,d+'/s',ignore=shutil.ignore_patterns('__pycache__','*.flac','*.mp4'));shutil.copy(H+'/parts.py',d+'/s');open(d+'/s/b1.py','w').write(V[n.strip('+')]);m=json.loads(json.dumps(M))
    if n[-1]=='+':m['bury'][0]['lift']=[[.55,1.45,'two people lift it']]
    json.dump(m,open(d+'/m.json','w'));p=subprocess.run([sys.executable,H+'/scene_check.py',d+'/m.json'],cwd=d+'/s',env={**os.environ,'VIDEO':'test'},capture_output=True,text=True);shutil.rmtree(d)
    g=lambda q:next((l for l in p.stdout.splitlines() if q in l),'(no line) '+p.stderr[-300:])
    a,b,h,l=g(' show door'),g(' bury support'),g(' dug touch'),g(' press front');x=w[4] if len(w)>4 else 'PP';k=lambda l:next((x for x in(P,F,N) if l.startswith(x)),'?');code=1 if F in w[1:3] or 'F' in x else 2 if N in w[1:3] else 0
    return w,k(a)==w[1] and k(b)==w[2] and (k(h)[0]+k(l)[0]).upper()==x and p.returncode==code,k(a),k(b),p.returncode,a,b,h,l
with cf.ThreadPoolExecutor(4) as X:R=list(X.map(one,WANT))
bad=0
for w,ok,a,b,c,la,lb,lh,ll in R:
    bad+=not ok;print(f"{'ok   ' if ok else 'WRONG'} {w[0]:14} door {a:10} bench {b:10} hand {lh[:4]} label {ll[:4]} exit {c}  {w[3]}")
    for l in(la,lb,lh,ll):l.startswith(P) or print('        '+l)
print(f'{len(R)-bad} of {len(R)} as expected');sys.exit(bool(bad))
