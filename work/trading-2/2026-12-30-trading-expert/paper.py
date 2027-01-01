"""S-618: practice account with pretend money. No account, no broker, no keys, no orders: it only reads rates and writes two files.
Usage: python3 paper.py <eurofxref-hist.zip or currencyconverter wheel> <output folder>
Starts with EUR 100 at the rate of 31 December 2026. Each rule on each pair gets 1/12 of the money, reset every day.
Every position for a day uses only rates that were known before it, so catching up later gives the same trades as running daily.
Rules, pairs and costs are the ones in backtest.py and stay as they are for the whole trial (until 31 March 2027)."""
import sys,os,csv,io,zipfile
START,END='2026-12-31','2027-03-31';NL={'moving averages 20/100':'Gemiddelden','breakout 55/20':'Uitbraak','return to average':'Terug naar gemiddelde'}
def load(path):
    z=zipfile.ZipFile(path);n=[x for x in z.namelist() if x.endswith('eurofxref-hist.zip')]
    if n:z=zipfile.ZipFile(io.BytesIO(z.read(n[0])))
    return sorted(csv.DictReader(io.TextIOWrapper(z.open(z.namelist()[0]),'utf-8')),key=lambda r:r['Date'])
def main(src,out):
    sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));import rules as B
    rows=load(src);days=None;legs={}
    for name,rule in B.RULES.items():
        for c in B.PAIRS:
            o=[(r['Date'],float(r[c])) for r in rows if r.get(c) not in(None,'','N/A')];d=[a for a,_ in o];p=[b for _,b in o]
            days=days or d
            if d!=days:raise SystemExit('the pairs have different dates: stop')
            k=d.index(START);pos=0;L=[]
            for i in range(len(p)-1):
                n=rule(p,i,pos)
                if i>=k and d[i+1]<=END:L.append((d[i+1],n,n*(p[i+1]/p[i]-1)-abs(n-(pos if i>k else 0))*B.COST))
                pos=n
            legs[name,c]=(L,rule(p,len(p)-1,pos))
    keys=list(legs);n=len(legs[keys[0]][0]);calm=risky=100.;led=[];top=calm;dd=0
    for j in range(n):
        r=sum(legs[k][0][j][2] for k in keys)/len(keys);calm*=1+r;risky=max(0.,risky*(1+30*r));top=max(top,calm);dd=max(dd,1-calm/top)
        led.append([legs[keys[0]][0][j][0],'%.4f'%(r*100),'%.2f'%calm,'%.2f'%risky]+[legs[k][0][j][1] for k in keys])
    os.makedirs(out,exist_ok=True)
    with open(os.path.join(out,'ledger.csv'),'w',newline='') as f:
        w=csv.writer(f);w.writerow(['date','result_percent','account_no_leverage','account_30x']+['%s EUR/%s'%k for k in keys]);w.writerows(led)
    e=lambda x:('€%.2f'%x).replace('.',',')
    t='# Oefenrekening met nepgeld\n\nGeen echt geld, geen account en geen orders. Bijgewerkt met de koersen tot en met **%s**.\n\n'%days[-1]
    t+='| Rekening | Begin | Nu |\n|---|---:|---:|\n| Zonder hefboom | €100,00 | %s |\n| Met 30 keer hefboom | €100,00 | %s |\n| Niets doen | €100,00 | €100,00 |\n\n'%(e(calm),e(risky))
    t+='**Handelsdagen:** %d. **Diepste daling zonder hefboom:** %s%%.\n\n'%(n,('%.1f'%(dd*100)).replace('.',','))
    t+='## Wat het programma nu doet\n\n| Patroon | '+' | '.join('EUR/'+c for c in B.PAIRS)+' |\n|---|'+'---|'*len(B.PAIRS)+'\n'
    w={1:'euro stijgt',-1:'euro daalt',0:'wacht'}
    for name in B.RULES:t+='| %s | '%NL[name]+' | '.join(w[legs[name,c][1]] for c in B.PAIRS)+' |\n'
    t+='\n"Euro stijgt" betekent: het programma gokt dat de euro meer waard wordt. Alle dagen staan in `ledger.csv`.\n\n## Goed om te weten\n\n- De oefening loopt van 31 december 2026 tot en met 31 maart 2027. De regels veranderen in die tijd niet.\n- Dit zijn dagkoersen van de Europese Centrale Bank. Rente zit er niet in, en kosten zijn een aanname van 0,02% per keer openen of sluiten.\n- Drie maanden is kort. Winst kan geluk zijn, en is geen reden om met echt geld te beginnen.\n'
    open(os.path.join(out,'oefenrekening.md'),'w').write(t);print(t)
if __name__=='__main__':main(*sys.argv[1:3])
