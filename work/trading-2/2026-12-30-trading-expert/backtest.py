"""S-618: small offline test of well known currency patterns. Pretend money only: no account, no broker, no orders.
Usage: python3 -I backtest.py <currencyconverter wheel>   (holds the European Central Bank's daily reference rates since 1999)
Rules and costs were fixed before the first run; nothing was tuned on the results."""
import sys,zipfile,io,csv,random,statistics as st
PAIRS=['USD','JPY','GBP','CHF'];COST=0.0002      # cost per full position opened or closed, as a share of its size
SPLIT='2016-01-01'
z=zipfile.ZipFile(sys.argv[1]);y=zipfile.ZipFile(io.BytesIO(z.read('currency_converter/eurofxref-hist.zip')))
rows=sorted(csv.DictReader(io.TextIOWrapper(y.open(y.namelist()[0]),'utf-8')),key=lambda r:r['Date'])
def series(c):
    o=[(r['Date'],float(r[c])) for r in rows if r.get(c) not in(None,'','N/A')];return [a for a,_ in o],[b for _,b in o]
mean=lambda x:sum(x)/len(x)
def cross(p,i,pos):return 0 if i<100 else (1 if mean(p[i-19:i+1])>mean(p[i-99:i+1]) else -1)
def breakout(p,i,pos):
    if i<55:return 0
    if p[i]>max(p[i-55:i]):return 1
    if p[i]<min(p[i-55:i]):return -1
    if pos==1 and p[i]<min(p[i-20:i]):return 0
    if pos==-1 and p[i]>max(p[i-20:i]):return 0
    return pos
def reversion(p,i,pos):
    if i<20:return 0
    w=p[i-19:i+1];m=mean(w);s=st.pstdev(w)
    if p[i]>m+2*s:return -1
    if p[i]<m-2*s:return 1
    if pos==1 and p[i]>=m or pos==-1 and p[i]<=m:return 0
    return pos
RULES={'moving averages 20/100':cross,'breakout 55/20':breakout,'return to average':reversion}
def daily(p,rule):
    """return per day at 1x; the position for day i+1 uses rates up to day i only"""
    pos=0;out=[]
    for i in range(len(p)-1):
        n=rule(p,i,pos);out.append((n*(p[i+1]/p[i]-1)-abs(n-pos)*COST));pos=n
    return out
def grow(r,lev,start=100.):
    e=start;top=e;dd=0
    for x in r:
        e*=1+lev*x
        if e<=0:return 0.,1.
        top=max(top,e);dd=max(dd,1-e/top)
    return e,dd
if __name__=='__main__':
    print('data',rows[0]['Date'],'to',rows[-1]['Date']);months=hit=half=0;double=0
    for name,rule in RULES.items():
        for c in PAIRS:
            d,p=series(c);r=daily(p,rule);k=next(i for i,x in enumerate(d) if x>=SPLIT)-1
            line=[]
            for a,b in((0,k),(k,len(r))):
                e,dd=grow(r[a:b],1);line.append('%7.1f (deepest fall %2.0f%%)'%(e,dd*100))
            e30=grow(r[k:],30);line.append('30x: %.2f'%e30[0])
            m={}
            for x,q in zip(d[k+1:],r[k:]):m.setdefault(x[:7],[]).append(q)
            for q in m.values():
                e,_=grow(q,30);months+=1;hit+=e>=10000;half+=e<=50;double+=e>=200
            print('%-24s EUR/%s  until 2015:%s | 2016 on:%s | %s'%(name,c,*line))
    print('months at 30x',months,'reached 10000:',hit,'doubled:',double,'lost half or more:',half)
    for c in PAIRS:
        d,p=series(c);m={}
        for i in range(1,len(p)):m.setdefault(d[i][:7],[]).append(abs(p[i]/p[i-1]-1))
        v=[]
        for q in m.values():
            e=100.
            for x in q:e*=1+30*x
            v.append(e)
        v.sort();print('always right, no costs, 30x, EUR/%s: median month %.0f, best %.0f, months above 10000: %d of %d'%(c,v[len(v)//2],v[-1],sum(x>=10000 for x in v),len(v)))
