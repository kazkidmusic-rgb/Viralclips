"""S-618: the three rules, four pairs and costs of backtest.py, unchanged. Frozen for the trial until 31 March 2027."""
import statistics as st
PAIRS=['USD','JPY','GBP','CHF'];COST=0.0002      # cost per full position opened or closed, as a share of its size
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
