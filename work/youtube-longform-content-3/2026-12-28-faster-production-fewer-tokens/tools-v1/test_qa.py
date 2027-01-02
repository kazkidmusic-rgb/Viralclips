"""python test_qa.py <good video with its plan> <thumbnail>, in the package folder"""
import sys,os,re,io,contextlib,subprocess,time,json,shutil
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));import qa
V,T=map(os.path.abspath,sys.argv[1:3]);bad=n=0;P=json.load(open(V+'.plan.json'));mine=[]
def quiet(*a,**k):
    b=io.StringIO();t=time.time()
    with contextlib.redirect_stdout(b):c,r=qa.run(*a,**k)
    return c,r,b.getvalue(),time.time()-t
def say(ok,s):
    global bad,n;n+=1;bad+=not ok;print('ok    ' if ok else 'WRONG ',s,flush=True)
clean=lambda t:sorted(l for l in re.sub(r'0x[0-9a-f]+|\(\d+(\.\d+)?m?s\)|\(\d+(\.\d+)?m\)','',t).splitlines() if l.strip() and not re.match(r'(fps|speed|bitrate|total_size|out_time\w*|frame|stream\w*|dup_frames|drop_frames|progress)=',l) and not l.startswith(('frame=','size=','video:','[out#')))
print('## Side by side is the same as one by one')
c1,r1,_,t1=quiet(V,T,False);f1=json.load(open(qa.O+'/flash.json'));b1=open(qa.O+'/box.json').read()
c2,r2,_,t2=quiet(V,T,True);f2=json.load(open(qa.O+'/flash.json'));b2=open(qa.O+'/box.json').read()
say(c1==0,f'one by one: the good video passes ({t1:.0f} s)');say(c2==0,f'side by side: the good video passes ({t2:.0f} s)');say(set(r1)==set(r2) and len(r1)==6,'the same six checks ran both ways')
for k in r1:say(r1[k][0]==r2[k][0] and clean(r1[k][2])==clean(r2[k][2]),'same output: '+k)
say(f1==f2 and b1==b2,'same flash counts and text boxes')
print('## The limits, just inside and just outside')
s=lambda i,l,p:f'Summary:\n    I:  {i} LUFS\n    LRA:  {l} LU\n    Peak:  {p} dBFS\n'
for i,l,p,w in((-17.0,3,-2.0,1),(-15.0,3,-2.0,1),(-17.1,3,-3,0),(-14.9,3,-3,0),(-17.3,3,-1.2,0),(-16,3,-1.9,0),(-16,8.0,-3,1),(-16,8.1,-3,0)):say(qa.sound(s(i,l,p))==bool(w),f'loudness {i}, range {l}, peak {p}: {"passes" if w else "fails"}')
F=dict(frames=1901,width=1920,most_flashes_in_a_second=3,most_red=3)
for k,v,w in((None,None,1),('most_flashes_in_a_second',4,0),('most_red',4,0),('frames',1900,0),('width',640,0)):say(qa.flashes({**F,**({k:v} if k else {})},1901)==bool(w),f'flashes with {k} = {v}: {"passes" if w else "fails"}' if k else 'flashes at the limit pass')
print('## A check that breaks, or that saw only a part')
save=qa.R+'/flash-saved.json';json.dump(f1,open(save,'w'));mine.append(save);fast={'flashes':f'cp "{save}" "{qa.O}/flash.json"'}
c,_,_,_=quiet(V,T,swap=fast);say(c==0,'control: with the saved flash result the run still passes')
for k in r1:
    c,r,_,_=quiet(V,T,swap={**fast,k:'false'});say(c==1 and not r[k][0],'breaks: '+k);c,r,_,_=quiet(V,T,swap={**fast,k:'true'});say(c==1 and not r[k][0],'says fine, gives no result: '+k)
J=qa.jobs(V,P,P['sha256'])
def cut(k,a,b,s,also=()):
    q=J[k][0];assert a in q,(a,q);c,r,_,_=quiet(V,T,swap={**fast,k:q.replace(a,b)});say(c==1 and not r[k][0],s)
cut('texts, margins, thumbnail',f'0:{P["voice_frames"]}','0:900','texts looked at in the first half only');cut('texts, margins, thumbnail',f'0:{P["voice_frames"]}',f'0:{P["voice_frames"]-280}','texts not looked at in the end screen')
for k in('decode','black, still, sound'):cut(k,'-map 0:v -map 0:a','-map 0:v -map 0:a -t 30','only 30 seconds read: '+k)
cut('pauses, overlaps, empty',' 3.25',' 0','times without the opening: pauses, overlaps, empty')
half=qa.R+'/half.mp4';subprocess.run(['ffmpeg','-v','error','-y','-i',V,'-t','40','-c','copy',half],check=True);mine.append(half)
cut('pauses, overlaps, empty',V,half,'another, shorter file: pauses, overlaps, empty');cut('pictures',V,half,'another, shorter file: pictures')
f=dict(f1,frames=960);json.dump(f,open(qa.R+'/f2.json','w'));mine.append(qa.R+'/f2.json');c,r,_,_=quiet(V,T,swap={'flashes':f'cp "{qa.R}/f2.json" "{qa.O}/flash.json"'});say(c==1 and not r['flashes'][0],'flashes counted in half of the frames')
one=dict(first=0,last=0,step=12,moments=1,with_text=1);say(not qa.texts('2 passed',one,1823),'texts from one moment fail')
print('## Wrong files')
def plan(v,**k):json.dump({**P,'sha256':qa.sha(v),**k},open(v+'.plan.json','w'));mine.extend([v,v+'.plan.json'])
def expect(name,v,k):c,r,o,_=quiet(v,T,swap=fast if k!='flashes' else {});early=not r;say(c==1 and (o.startswith('FAIL') if early else bool(k) and not r[k][0]),name+(': refused at the start' if early else f': caught by "{k}"'))
plan(half);expect('video cut off after 40 s',half,None)
x=qa.R+'/no-plan.mp4';shutil.copy(V,x);mine.append(x);expect('no plan',x,None);shutil.copy(V+'.plan.json',x+'.plan.json');mine.append(x+'.plan.json')
with open(x,'ab') as h:h.write(b'\0'*8)
expect('one other byte than in the plan',x,None)
def ff(o,*a):subprocess.run(['ffmpeg','-v','error','-y','-i',V,*a,o],check=True);plan(os.path.abspath(o));return os.path.abspath(o)
expect('sound 1 dB softer, -17.3 LUFS',ff('b1.mp4','-af','volume=-1dB','-c:v','copy'),'black, still, sound');expect('sound 6 dB louder',ff('b2.mp4','-af','volume=6dB','-c:v','copy'),'black, still, sound')
expect('one second of black',ff('b3.mp4','-vf',"drawbox=t=fill:color=black:enable='between(t,30,31)'",'-c:a','copy','-preset','ultrafast'),'black, still, sound')
expect('ten white flashes',ff('b4.mp4','-vf',"drawbox=t=fill:color=white:enable='between(t,50,52)*lt(mod(t,0.2),0.1)'",'-c:a','copy','-preset','ultrafast'),'flashes')
d=bytearray(open(V,'rb').read());m=len(d)//2;d[m:m+20000]=b'\x5a'*20000;x=qa.R+'/b5.mp4';open(x,'wb').write(d);plan(x);expect('20,000 damaged bytes',x,'decode')
for f in set(mine):os.path.exists(f) and os.remove(f)
print(f'{n-bad} of {n} as expected');sys.exit(bool(bad))
