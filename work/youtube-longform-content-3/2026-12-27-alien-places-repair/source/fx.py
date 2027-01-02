import sys
def fx(f,L):
    q=open(f).read()
    for a,b in L:
        assert q.count(a)==1,(q.count(a),a);q=q.replace(a,b)
    open(f,'w').write(q)
