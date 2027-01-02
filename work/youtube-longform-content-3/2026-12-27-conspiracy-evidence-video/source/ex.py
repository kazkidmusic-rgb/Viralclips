import json
p='/root/.claude/projects/-home-user-Viralclips/1df42788-84a3-5606-a933-4cdc26ccbe91.jsonl';best=None
for l in open(p):
    if 'enlarged things always sit in a frame' in l:
        d=json.loads(l)
        for b in (d.get('message',{}).get('content') or []):
            if isinstance(b,dict) and b.get('type')=='tool_use' and 'command' in b['input'] and 'def board' in b['input']['command'] and 'transcript' not in b['input']['command']:best=b['input']['command']
s=best;i=s.index("python3 - <<'E'\n")+16;j=s.index("\nE\n",i);t=s[i:j]
t=t.replace("from r import r","""
def r(f,*q):
    s=open(f).read()
    for a,b in q:
        if s.count(a)!=1:print('MISS',f,s.count(a),a[:90]);continue
        s=s.replace(a,b)
    open(f,'w').write(s)""")
open('patch.py','w').write(t)
