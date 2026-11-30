import json,glob,os,re
from collections import Counter
S={}
for f in glob.glob("archive/**/price_volume_*.json",recursive=True):
    m=re.match(r"price_volume_\d+_(.+)\.json",os.path.basename(f))
    if m and m.group(1) in ("BTCUSDT","ETHUSDT"): S[m.group(1)]=json.load(open(f))
D=[d for d in sorted(set(S["BTCUSDT"])&set(S["ETHUSDT"])) if S["BTCUSDT"][d]>0 and S["ETHUSDT"][d]>0]
b=[S["BTCUSDT"][d] for d in D]
print("clean_days",len(D),"dropped",len(set(S["BTCUSDT"])&set(S["ETHUSDT"]))-len(D))
c=Counter()
for i in range(30,len(b)):
    r=100*sum(b[j]/b[j-1]-1 for j in range(i-29,i+1))
    c["BULL_STRONG" if r>15 else "BULL" if r>5 else "FLAT" if r>-5 else "BEAR" if r>-15 else "CRASH"]+=1
print(dict(c))
print("bear+crash %",round(100*(c["BEAR"]+c["CRASH"])/sum(c.values()),1))
