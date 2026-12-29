"""python test_qa.py <good video> <thumbnail>, in the package folder: side by side gives the same results as one by one, and every kind of failure fails the run"""
import sys,os,re,io,contextlib,subprocess,time,json
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));import qa
V,T=map(os.path.abspath,sys.argv[1:3]);bad=0
def quiet(*a,**k):
    b=io.StringIO();t=time.time()
    with contextlib.redirect_stdout(b):c,r=qa.run(*a,**k)
    return c,r,b.getvalue(),time.time()-t
def say(ok,s):
    global bad;bad+=not ok;print('ok    ' if ok else 'WRONG ',s,flush=True)
clean=lambda t:sorted(l for l in re.sub(r'0x[0-9a-f]+|\(\d+(\.\d+)?m?s\)|\d+(\.\d+)?x|elapsed=\S+|speed=\S+|bitrate=\S+','',t).splitlines() if l.strip() and not l.startswith(('frame=','size=','video:','[out#')))
c1,r1,_,t1=quiet(V,T,False);f1=json.load(open(qa.O+'/flash.json'));b1=open(qa.O+'/box.json').read()
c2,r2,_,t2=quiet(V,T,True);f2=json.load(open(qa.O+'/flash.json'));b2=open(qa.O+'/box.json').read()
say(c1==0,f'one by one: good video passes ({t1:.0f} s)');say(c2==0,f'side by side: good video passes ({t2:.0f} s)')
say(set(r1)==set(r2) and len(r1)==6,'the same six checks ran both ways')
for k in r1:say(r1[k][0]==r2[k][0] and clean(r1[k][2])==clean(r2[k][2]),'same output: '+k)
say(f1==f2 and b1==b2,'same flash counts and text boxes')
# a check that breaks must fail the run; the slow flash check is replaced by its saved result, so that the test stays short
save=os.path.join(qa.R,'flash-saved.json');json.dump(f1,open(save,'w'));fast={'flashes':f'cp "{save}" "{qa.O}/flash.json"'}
c,_,_,_=quiet(V,T,swap=fast);say(c==0,'control: with the saved flash result the run still passes')
for k in r1:
    c,r,_,_=quiet(V,T,swap={**fast,k:'false'});say(c==1 and not r[k][0],'one check breaks, the run fails: '+k)
c,r,_,_=quiet(V,T,swap={**fast,'flashes':'true'});say(c==1 and not r['flashes'][0],'a check that says fine but gives no result fails')
def ff(o,*a):subprocess.run(['ffmpeg','-v','error','-y',*a,o],check=True);return os.path.abspath(o)
def expect(name,v,k,**w):
    c,r,_,_=quiet(v,T,swap={**fast,**w.get('swap',{})});say(c==1 and not r[k][0],f'{name}: caught by "{k}"')
expect('sound 6 dB too loud',ff('bad-loud.mp4','-i',V,'-af','volume=6dB','-c:v','copy'),'black, still, sound')
expect('one second of black',ff('bad-black.mp4','-i',V,'-vf',"drawbox=t=fill:color=black:enable='between(t,30,31)'",'-c:a','copy','-preset','ultrafast'),'black, still, sound')
d=bytearray(open(V,'rb').read());m=len(d)//2;d[m:m+20000]=os.urandom(20000);open('bad-data.mp4','wb').write(d);expect('damaged file',os.path.abspath('bad-data.mp4'),'decode')
x=ff('bad-flash.mp4','-i',V,'-vf',"drawbox=t=fill:color=white:enable='between(t,50,52)*lt(mod(t,0.2),0.1)'",'-c:a','copy','-preset','ultrafast')
c,r,_,_=quiet(x,T);say(c==1 and not r['flashes'][0],'ten white flashes: caught by "flashes" (real check)')
for f in('bad-loud.mp4','bad-black.mp4','bad-data.mp4','bad-flash.mp4','flash-saved.json'):os.remove(f)
print('all as expected' if not bad else f'{bad} WRONG');sys.exit(bool(bad))
