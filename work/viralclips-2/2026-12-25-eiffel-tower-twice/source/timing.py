import json
q=json.load(open('out/t.json'));s=lambda i:round(q[i]['start']-.15,3)
def at(i,f):return round(q[i]['start']+(q[i]['end']-q[i]['start'])*f,3)
end=round(q[-1]['end']+1.25,3);dur=round(end+2.6,2)
cuts=[('hook',0),('street',s(1)),('paper',s(2)),('idea',s(3)),('disg',s(4)),('hotel',at(4,.5)),('scrap',s(5)),('hush',s(6)),('crowd',at(6,.53)),('money',s(7)),('train',s(8)),('twist',s(9)),('shame',s(10)),('cafe',s(11)),('sale',s(12)),('chase',s(13)),('end',end)]
sp=["Imagine buying|the Eiffel Tower…|only to find out|the person who|sold it to you|never owned it.","In 1925,|a con artist named|Victor Lustig|was walking|through Paris.","He read in a newspaper|that maintaining|the Eiffel Tower|was costing the city|a fortune.","Then he had|a ridiculous idea.","He pretended to be|a high-ranking|government official|and invited several|scrap metal dealers|to a secret meeting.","He told them|the French government|wanted to tear down|the Eiffel Tower|and sell it|for scrap metal.","But the deal had to|remain secret|because the public|would be furious.","One dealer|believed him|and paid a huge|sum of money.","Lustig took the money|and fled to Austria.","But here's|the real twist.","The buyer was|so embarrassed|that he didn't dare|report the scam|to the police.","When Lustig found out,|he decided|he wasn't done yet.","He returned to Paris|to sell|the Eiffel Tower|AGAIN.","This time,|the police were alerted."]
ch=[]
for i,l in enumerate(q):
    p=sp[i].split('|');n=[len(x)+2+(3 if x[-1] in ',…' else 0) for x in p];a=l['start']
    for j,x in enumerate(p):
        b=a+(l['end']-l['start'])*n[j]/sum(n);ch.append(dict(t=x,a=round(a-.04,3),b=round(b-.04 if j<len(p)-1 else b+.2,3)));a=b
ch[0]['a']=0
j=[c['t'] for c in ch].index('AGAIN.');ch[j]['a']=round(q[12]['end']-0.47-.04,3);ch[j-1]['b']=ch[j]['a']
json.dump(dict(lines=q,cuts=[dict(scene=a,at=b) for a,b in cuts],dur=dur,chunks=ch),open('out/timing.json','w'));print(dur,cuts)
