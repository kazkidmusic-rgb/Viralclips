import json,glob,re,run2 as run
D={}
for f in glob.glob('aud_*.json'):
    for a,b,x,y in json.load(open(f)):
        q=D.setdefault((a,b),[x,y]);q[0]=min(q[0],x);q[1]=max(q[1],y)
J=json.load(open('vo.json'))
for (a,b),(x,y) in sorted(D.items(),key=lambda z:z[1]):
    x/=24;y=y/24+.17
    if any(c.isalpha() for c in b) and y-x<2.1:
        i=int(a);G=[k for k in range(len(J)-1) if x-.1<J[k+1]['start']-.15 and J[k]['end']+.2<=y+.35];print(f'{x+3.25:.1f}-{y+3.25:.1f} {y-x:.1f}',a,repr(b),'end',round(run.T0[i+1],1),'gaps',G)
