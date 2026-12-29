"""real token counters of one Claude Code session, from its own log. usage: python3 -I tokens.py <session.jsonl> [more.jsonl]   counts each model answer once"""
import sys,json,collections
seen={};n=0
for f in sys.argv[1:]:
    for l in open(f,errors='replace'):
        try:d=json.loads(l)
        except ValueError:continue
        m=d.get('message') or {}
        if d.get('type')=='assistant' and isinstance(m,dict) and m.get('usage'):seen[m.get('id') or n]=(d.get('timestamp','')[:13],m['usage']);n+=1
H=collections.defaultdict(collections.Counter);K=dict(input_tokens='new input',cache_creation_input_tokens='written to cache',cache_read_input_tokens='read from cache',output_tokens='output')
for h,u in seen.values():
    H[h]['answers']+=1
    for k,v in K.items():H[h][v]+=u.get(k) or 0
T=sum(H.values(),collections.Counter());C=['answers',*K.values()]
print('| hour (UTC) | '+' | '.join(C)+' |\n|'+'---|'*(len(C)+1))
for h in sorted(H):print(f'| {h} | '+' | '.join(f'{H[h][c]:,}' for c in C)+' |')
print('| total | '+' | '.join(f'{T[c]:,}' for c in C)+' |')
