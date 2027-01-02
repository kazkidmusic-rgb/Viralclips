import json
q=json.load(open('out/t.json'));pl=json.load(open('src/plan.json'));sp=[l[1] for l in pl]
end=round(q[-1]['end']+1.3,3);dur=round(end+2.7,2)
cuts=[];
for i,l in enumerate(pl):
    if l[0]:cuts.append((l[0],0 if i==0 else round(q[i]['start']-.2,3)))
cuts.append(('end',end))
exec(open('src/chunks.py').read())
