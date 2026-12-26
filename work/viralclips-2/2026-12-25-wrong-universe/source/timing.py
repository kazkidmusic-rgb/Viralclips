import json
q=json.load(open('out/t.json'));s=lambda i,o=.2:round(q[i]['start']-o,3)
end=round(q[-1]['end']+1.4,3);dur=round(end+2.7,2)
cuts=[('open',0)]+[(n,s(i+1)) for i,n in enumerate('mandela news funeral headlines released beginning tail brands evidence timeline psych change question never know'.split())]+[('end',end)]
sp=["What if your memories|belong to|a different universe?","Millions of people|remember Nelson Mandela|dying in prison|during the 1980s.","They remember the news.","The funeral.","The headlines.","But Mandela was released|from prison in 1990|and died in 2013.","And that's|just the beginning.","Some people remember|Pikachu having|a black tip|on his tail.","Others remember|the spelling of|famous brands|completely differently.","Some believe|these memories are|evidence that our universe|somehow changed.","That we moved into|another timeline|without noticing.","But psychologists|have another explanation.","Human memory|can change over time,|and entire groups|can share the same|false memory.","Still, there's|one question.","If you remember|something that|never happened...","How would|you ever know?"]
exec(open('src/chunks.py').read())
