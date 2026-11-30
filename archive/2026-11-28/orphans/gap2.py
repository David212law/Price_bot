import json,glob,statistics as st
fs=[x for x in sorted(glob.glob("archive/**/price_volume_*.json",recursive=True)) if "BTCUSDT" in x]
d=json.load(open(fs[0])); k=sorted(d); v=[float(d[x]) for x in k]
post=[];norm=[];pairs=[];c=0
for i in range(len(k)):
    if v[i]==0:
        c+=1; continue
    if i>0:
        if c>0: post.append(v[i]); pairs.append((c,v[i]))
        else: norm.append(v[i])
    c=0
print("n_post",len(post),"n_norm",len(norm))
if norm and post:
    an=st.mean([abs(x) for x in norm]); ap=st.mean([abs(x) for x in post])
    print("abs_norm",round(an,5),"abs_post",round(ap,5),"ratio",round(ap/an,2))
for lo,hi in ((1,1),(2,3),(4,6),(7,12),(13,99)):
    g=[abs(r) for (n,r) in pairs if lo<=n<=hi]
    print("gapi",lo,hi,"n",len(g),"absmean",round(st.mean(g),5) if g else "-")
s=1.0
for x in v: s*=1+x
print("prod",round(s,4),"sum",round(sum(v),4))
