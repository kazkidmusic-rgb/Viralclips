import json,glob,re,run
D={}
for f in glob.glob('aud_*.json'):
    for a,b,x,y in json.load(open(f)):
        q=D.setdefault((a,b),[x,y]);q[0]=min(q[0],x);q[1]=max(q[1],y)
J=json.load(open('vo.json'))
for (a,b),(x,y) in sorted(D.items(),key=lambda z:z[1]):
    x/=24;y=y/24+.17;d=y-x
    if d<1.95 and any(c.isalpha() for c in b) and not re.search(r'(\d VOLTS|°C|\d H \d+ MIN)$',b):
        i=run.NAME.index(a);G=[k for k in range(len(J)-1) if x-.1<J[k+1]['start']-.15 and J[k]['end']+.2<=y+.35]
        cur=[k for k in range(len(J)) if J[k]['start']<=x+.3][-1]
        print(f'{x:.1f}-{y:.1f} {d:.1f}',a,repr(b),'shotend',round(run.T0[i+1],1),'gap after',G,'| s%d'%cur,J[cur]['text'][:90])
