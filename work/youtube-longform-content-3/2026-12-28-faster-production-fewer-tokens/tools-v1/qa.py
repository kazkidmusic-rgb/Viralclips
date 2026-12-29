"""every measured check of one export, side by side. usage, in the package folder:  python qa.py <video> <thumbnail> [--one-by-one]
Same checks and commands as qa.sh. New: each check now has a pass rule, and one failed or missing check fails the whole run (exit 1).
"look" means that a person must decide; it is printed, and it is not a pass or a failure. Pictures to look at: qa-out/dense*"""
import sys,os,re,json,shutil,subprocess,time,concurrent.futures as cf
R=os.getcwd();PY=R+'/venv/bin/python';O=R+'/qa-out'
def sh(c,cwd=R,env={}):p=subprocess.run(c,shell=True,cwd=cwd,env={**os.environ,'VIDEO':os.environ.get('VIDEO','test'),**env},capture_output=True,text=True);return p.returncode,p.stdout+p.stderr
def jobs(V,T,N):
    pw=sh("node -p \"require.resolve('playwright/package.json')\" 2>/dev/null || echo /opt/node-tools/node_modules/playwright/package.json")[1].strip();D=os.path.dirname(pw);q=f'"{V}"'
    num=lambda t,k:float(re.search(r'^ +'+k+r': +(-?[\d.]+)',t[t.rindex('Summary:'):],re.M)[1])
    def sound(t):return -17.5<=num(t,'I')<=-14.5 and num(t,'LRA')<=8 and num(t,'Peak')<=-1
    def flash(t):d=json.load(open(O+'/flash.json'));return d['frames']==N and d['most_flashes_in_a_second']<=3 and d['most_red']<=3
    # name: command, folder, extra settings, pass rule on the printed text, what a person must look at
    return {'decode':(f'ffmpeg -v error -i {q} -f null -',R,{},lambda t:not t.strip(),None),
     'texts, margins, thumbnail':(f'{PY} ../qa/label_boxes.py 0:{N-78} "{O}/box.json" && cd ../qa && node {D}/cli.js test -c . media.spec.js --trace off 2>&1 | tail -8; exit ${{PIPESTATUS[0]}}',R+'/src',dict(NODE_PATH=os.path.dirname(D),QA_DIR=O+'/in',QA_BOXES=O+'/box.json',QA_EVID=O+'/ev',PW_OUT=O+'/pw'),lambda t:re.search(r'\d+ passed',t) and not re.search(r'\d+ (failed|skipped|flaky|did not run)',t),None),
     'black, still, sound':(f'ffmpeg -nostats -i {q} -vf "blackdetect=d=0.1:pix_th=0.05,freezedetect=n=0.0008:d=2.5" -af ebur128=peak=true -f null -',R,{},lambda t:'black_start' not in t and sound(t),r'freeze_(?:start|duration): [\d.]+'),
     'pauses, overlaps, empty':(f'{PY} ../qa/check_video.py {q} vo.json "{O}/box.json"',R+'/src',{},lambda t:t.count('## ')==3 and 'none among the moments checked' in t and re.search(r'none in \d+ pictures',t),r'.*CHECK.*'),
     'flashes':(f'{PY} flash/fast.py {q} 1920 "{O}/flash.json"',R,{},flash,None),
     'pictures':(f'{PY} qa/dense.py {q} 0.5 "{O}/dense"',R,{},lambda t:any(f.startswith('dense') for f in os.listdir(O)),None)}
def run(V,T,side=True,swap={}):
    shutil.rmtree(O,ignore_errors=True);[os.makedirs(O+'/'+d) for d in('in','ev')];shutil.copy(V,O+'/in/video-v1.mp4');shutil.copy(T,O+'/in/thumbnail-v1.jpg')
    n=sh(f'ffprobe -v error -select_streams v -show_entries stream=nb_frames -of csv=p=0 "{V}"')[1].strip()
    if not n.isdigit() or int(n)<100:print('FAIL  the video can\'t be read');return 1,{}
    J=jobs(V,T,int(n));res={}
    def one(k):
        c,d,e,rule,look=J[k];c=swap.get(k,c);t0=time.time();code,t=sh(f"bash -c '{c}'" if 'PIPESTATUS' in c else c,d,e)
        try:ok=code==0 and bool(rule(t))
        except Exception as x:ok=False;t+=f'\n(no result: {x!r})'
        open(O+'/'+re.sub(r'\W+','-',k)+'.txt','w').write(t);return k,ok,code,t,sorted(set(re.findall(look,t))) if look else [],time.time()-t0
    first=['texts, margins, thumbnail'];rest=[k for k in J if k not in first and k!='pauses, overlaps, empty']
    chain=lambda ks:[one(k) for k in ks]                       # check_video needs the text boxes, so it comes after the texts
    G=[first+['pauses, overlaps, empty']]+[[k] for k in rest]
    with cf.ThreadPoolExecutor(4 if side else 1) as X:
        for a in X.map(chain,G):
            for k,*z in a:res[k]=z
    for k in J:
        ok,code,t,look,s=res[k];print(f"{'pass' if ok else 'FAIL'}  {k}  ({s:.0f} s)");[print('      look: '+l.strip()) for l in look]
        ok or print('      '+'\n      '.join(t.strip().splitlines()[-6:]))
    good=len(res)==len(J)==6 and all(z[0] for z in res.values());print('ALL MEASURED CHECKS PASSED' if good else 'NOT PASSED');return 0 if good else 1,res
if __name__=='__main__':
    a=[os.path.abspath(x) for x in sys.argv[1:] if x[0]!='-'];sys.exit(run(a[0],a[1],'--one-by-one' not in sys.argv)[0])
