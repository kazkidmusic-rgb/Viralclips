import json
q=json.load(open('out/t.json'));s=lambda i,o=.2:round(q[i]['start']-o,3)
end=round(q[-1]['end']+2.0,3);dur=round(end+2.7,2)
cuts=[('roof',0),('santa',s(1)),('awake',s(2)),('clock',s(3)),('fire',round(q[3]['start']+1.45,3)),('listen',s(4)),('stairs',s(5)),('door',s(6)),('grab',s(7)),('shake',s(8)),('warn',s(9)),('lock',s(10)),('behind',s(11)),('lookup',s(13)),('smile',s(14)),('know',s(17)),('turn',s(18)),('end',end)]
sp=["Every Christmas Eve,|a little girl heard|someone walking|on the roof.","Her parents told her|it was Santa.","But this year,|she decided|to stay awake.","At exactly midnight,|she heard footsteps|coming down|the chimney.","Then she heard|her mother's voice|whisper|from downstairs.","“Sweetheart…|come down.|Santa brought you|something.”","The little girl opened|her bedroom door.","But just as|she stepped|into the hallway,|her mother grabbed her|from behind|and pulled her|back inside.","Her mother|was shaking.","“Whatever you do,|don't go downstairs.|That's not me.”","They locked the door|and stayed silent.","Then, from the|other side of the door,|her mother's voice|spoke again.","“Honey…|who are you|talking to?”","The little girl looked|up at her mother.","Her mother smiled.","And whispered…","“She's getting better|at this|every year.”","That was when|the girl realized…","The woman|holding her hand|had never been|her mother."]
ch=[]
for i,l in enumerate(q):
    p=sp[i].split('|');n=[len(x)+2+(5 if x.rstrip('”')[-1] in ',….' and k<len(p)-1 else 0) for k,x in enumerate(p)];a=l['start']
    for j,x in enumerate(p):
        b=a+(l['end']-l['start'])*n[j]/sum(n);ch.append(dict(t=x,a=round(a-.04,3),b=round(b-.04 if j<len(p)-1 else b+.2,3)));a=b
ch[0]['a']=0
json.dump(dict(lines=q,cuts=[dict(scene=a,at=b) for a,b in cuts],dur=dur,chunks=ch),open('out/timing.json','w'));print(dur,cuts)
