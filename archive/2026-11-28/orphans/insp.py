import json,glob,os
F=sorted(glob.glob("archive/**/price_volume_*.json",recursive=True))
print("files",len(F))
f=[x for x in F if "BTCUSDT" in x][0]
print(f)
d=json.load(open(f))
k=sorted(d)
print("n_keys",len(k),k[0],k[-1])
print("val_type",type(d[k[0]]).__name__)
print("first5",[(x,d[x]) for x in k[:5]])
nz=[x for x in k if d[x]]
print("nonzero",len(nz),"of",len(k))
print("nz_first5",[(x,d[x]) for x in nz[:5]])
v=[d[x] for x in nz]
print("min",round(min(v),6),"max",round(max(v),6))
