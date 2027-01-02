import re,json,glob
J=json.load(open('vo.json'))
for f in ("b1","b2","b3","cues"):
    try:s=open(f+'.py').read()
    except:continue
    for i,w in re.findall(r"\bwd?\((\d+),'([^']*)'\)",s):
        if w not in J[int(i)]['text']:print(f,i,w,'|',J[int(i)]['text'])
