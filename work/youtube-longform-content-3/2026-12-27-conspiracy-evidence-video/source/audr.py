import json,glob,run
D={}
for f in glob.glob('aud_*.json'):
    for a,b,x,y in json.load(open(f)):
        k=(int(a),b);u=D.get(k,(1e9,0));D[k]=(min(u[0],x),max(u[1],y))
for (k,s),(x,y) in sorted(D.items()):
    d=(y-x+4)/24;need=max(2.,.9+.33*len(s.split())) + (.0)
    if d<need and not s.replace(',','').replace('+','').split()[0].isdigit() and s not in('?',):print(k,run.NAME[k],repr(s),round(d,2),'s; end of scene',round(run.T0[k+1],2),'need',round(need-d,2))
