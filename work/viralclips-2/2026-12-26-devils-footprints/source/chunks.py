assert len(sp)==len(q)
ch=[]
for i,l in enumerate(q):
    w=lambda z:__import__('re').sub(r"[^a-z0-9]","",z.lower().replace('’',"'"));assert w(sp[i])==w(l['text']),(sp[i],l['text'])
    p=sp[i].split('|');n=[len(x)+2+(5 if x.rstrip('”')[-1] in ',….:' and k<len(p)-1 else 0) for k,x in enumerate(p)];a=l['start']
    for j,x in enumerate(p):
        b=a+(l['end']-l['start'])*n[j]/sum(n);ch.append(dict(t=x,a=round(a-.04,3),b=round(b-.04 if j<len(p)-1 else b+.2,3)));a=b
ch[0]['a']=0
json.dump(dict(lines=q,cuts=[dict(scene=a,at=b) for a,b in cuts],dur=dur,chunks=ch),open('out/timing.json','w'));print(dur,cuts)
