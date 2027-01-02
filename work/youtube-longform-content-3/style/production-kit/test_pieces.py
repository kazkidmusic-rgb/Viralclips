"""Small made-up video of 5 scenes to test that pieces.py makes the right pieces again. Run: python test_pieces.py [other pieces.py]
0 first · 1 before (says sentence 0) · 2 after (page turn, shows the last picture of 1) · 3 apart (says sentence 1) · 4 outro"""
import os,sys,json,shutil,subprocess,tempfile
src=os.path.abspath(sys.argv[1] if len(sys.argv)>1 else 'pieces.py');fnt=os.path.abspath('../fnt');D=tempfile.mkdtemp();W=D+'/v';os.makedirs(W);os.symlink(fnt,D+'/fnt');shutil.copy(src,W+'/pieces.py')
open(W+'/run.py','w').write('''
import json,skia
class Said(list):
    used=set()
    def __getitem__(s,i):Said.used.add(i);return list.__getitem__(s,i)
J=Said(json.load(open('vo.json')));SH=[];CARDS=[];CD={};TURN={2:.4};_c={};_im={};FPS=24
def shot(t):return lambda f:SH.append((t,f,f.__name__))
def words(c,s,y):c.drawString(s,200,y,skia.Font(None,90),skia.Paint(Color=0xFFFFFFFF))
@shot(0.)
def first(c,t):words(c,'first',300)
@shot(4.)
def before(c,t):words(c,J[0]['text'],300)
@shot(5.)
def after(c,t):words(c,'after',600)
@shot(6.)
def apart(c,t):words(c,J[1]['text'],300)
@shot(7.)
def outro(c,t):pass
SHOTS=[(a,b) for a,b,n in SH];NAME=[n for *_,n in SH];END=8.;T0=[a for a,_ in SHOTS]+[END]
def frame(n,c):
    T=n/FPS;k=max(i for i in range(5) if T0[i]<=T+1e-6);t=T-T0[k];c.resetMatrix();c.clear(0xFF203050);SHOTS[k][1](c,t)
    if k in TURN and t<TURN[k]:
        if k not in _im:s=skia.Surface(1920,1080);s.getCanvas().clear(0xFF203050);SHOTS[k-1][1](s.getCanvas(),1.);_im[k]=s.makeImageSnapshot()
        c.drawImage(_im[k],-1920*t/TURN[k],0)
''')
open(W+'/intro.py','w').write('def frame(c,t,own):c.clear(0xFF000000)\n');open(W+'/ending.py','w').write('LEN=1.\ndef draw(c,t):c.clear(0xFF101010)\n')
say=lambda a,b:json.dump([dict(text=a,start=4.,end=5.),dict(text=b,start=6.,end=7.)],open(W+'/vo.json','w'))
def go(*a):r=subprocess.run([sys.executable,'pieces.py',*a],cwd=W,capture_output=True,text=True,env={**os.environ,'PARTS':D+'/parts'});assert r.returncode==0,r.stderr[-800:];return r.stdout
def again():return eval(go('plan').split('again:')[1])
def make():go('make',D+'/s.wav',D+'/o.mp4')
def dep():
    """the picture the page turn starts with, taken from the finished video"""
    return subprocess.run(['ffmpeg','-v','error','-ss',str(78/24+5.),'-i',D+'/o.mp4','-frames:v','1','-f','md5','-'],capture_output=True,text=True).stdout
subprocess.run(['ffmpeg','-v','error','-y','-f','lavfi','-i','sine=d=11.25:r=48000',D+'/s.wav'],check=True);ok=[]
def t(name,got,want):ok.append(got==want);print('ok  ' if got==want else 'FAIL',name,got if got==want else (got,'expected',want))
say('one','two');go('parts');t('new video: everything',again(),['first','before','after','apart']);make();t('nothing changed',again(),[]);p1=dep()
say('ONE','two');t('sentence of the scene before a page turn, same time',again(),['before','after']);make();t('done after making them',again(),[]);t('page turn shows the new sentence',dep()!=p1,True)
say('ONE','TWO');t('sentence of a separate scene',again(),['apart']);make()
s=open(W+'/run.py').read();open(W+'/run.py','w').write(s.replace("'after',600","'after',620"));t('drawing of the page-turn scene only',again(),['after']);make()
s=open(W+'/run.py').read();open(W+'/run.py','w').write(s.replace("J[0]['text'],300","J[0]['text'],310"));t('drawing of the scene before a page turn',again(),['before','after']);make()
q=open(W+'/pieces.py').read();open(W+'/pieces.py','w').write(q.replace('VERSION=2','VERSION=3') if 'VERSION=2' in q else q+'\nX=1\n');t('other version of pieces.py: everything',again(),['first','before','after','apart'])
shutil.rmtree(D);print(sum(ok),'of',len(ok));sys.exit(0 if all(ok) else 1)
