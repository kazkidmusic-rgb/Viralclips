import re
t=open('n8.md').read();P=re.split(r'^## (.+)$',t,flags=re.M)[1:];o=[];n=0
for h,b in zip(P[::2],P[1::2]):
    b=' '.join(b.split());n+=len(b.split());S=re.split(r'(?<=[.?!])(?<!\bE\.)(?<!\bN\.)\s+',b);G=[];c=''
    # groups of sentences that belong together, at most ~300 letters
    for s in S:
        if c and len(c)+len(s)>300:G.append(c);c=s
        else:c=(c+' '+s).strip()
    if len(c)<70 and G and len(G[-1])+len(c)<380:G[-1]+=' '+c
    else:G.append(c)
    o.append('['+h.replace('·','-')+']\n'+'\n\n'.join(G)+'\n')
open('nar.txt','w').write('\n'.join(o));print(n)
