import json
q=json.load(open('out/t.json'))
first={}
for i,l in enumerate(q): first.setdefault(l['scene'],l['start'])
cuts=[{'scene':s,'at':0 if s==1 else round(a-.18,3)} for s,a in first.items()]
end=q[-1]['end'];cuts.append({'scene':9,'at':round(end+.75,3)});dur=round(end+.75+1.75,2)
sp={0:"My daughter draws|the same man|every night.",1:"On Monday, he stood|at the edge|of the woods.",2:"On Tuesday,|he was at our gate.",3:"On Wednesday,|he was at our front door.",4:"I told her,|he isn't real.",5:"She said:|“He told me|you'd say that.”",6:"Last night's drawing|was her own bedroom.",7:"She was in it,|fast asleep.",8:"But it was drawn|from inside|the wardrobe.",9:"I asked her|why she drew it.",10:"She whispered:|“I didn't.”"}
ch=[]
for i,l in enumerate(q):
    p=sp[i].split('|');n=[len(x)+2 for x in p];a=l['start']
    for j,x in enumerate(p):
        b=a+(l['end']-l['start'])*n[j]/sum(n);ch.append(dict(t=x,a=round(a-.04,3),b=round(b-.04 if j<len(p)-1 else b+.2,3)));a=b
ch[0]['a']=0
json.dump(dict(lines=q,cuts=cuts,dur=dur,chunks=ch),open('out/timing.json','w'));print(dur,cuts)
