import json,glob,datetime
from collections import Counter
f=[x for x in sorted(glob.glob("archive/**/price_volume_*.json",recursive=True)) if "BTCUSDT" in x][0]
d=json.load(open(f)); k=sorted(d)
W=["Mon","Tue","Wed","Thu","Fri","Sat","Sun"]
c=Counter(datetime.date.fromisoformat(x).weekday() for x in k if not d[x])
print("zero_by_weekday",{W[i]:c[i] for i in range(7)})
runs=[];cur=0
for x in k:
    if not d[x]: cur+=1
    elif cur: runs.append(cur);cur=0
if cur: runs.append(cur)
print("n_runs",len(runs),"longest",sorted(runs)[-5:])
print("mean_run",round(sum(runs)/len(runs),1) if runs else 0)
