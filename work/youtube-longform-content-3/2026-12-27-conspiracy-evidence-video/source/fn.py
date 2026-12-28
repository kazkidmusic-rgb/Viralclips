import re,sys
for f in ('b1','b2','b3'):
    s=open(f+'.py').read()
    for m in re.split(r'(?=^@shot)|(?=^card\()',s,flags=re.M):
        q=re.search(r'^def (\w+)',m,re.M)
        if q and q[1] in sys.argv[1].split(','):print('##',f);print(m)
