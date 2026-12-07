import numpy as n
E=lambda a:eval(a)
R=[]
for i in open(0):
    a,*i=i.split()
    if len(i)==3:R+={'':E(i[2]),a:1},
    if len(i)==4:R+={'':E(i[1]),a:1,i[3]:-1},
    if len(i)==5:R+={'':(0,0),a:1,i[2]:-0.5,i[4]:-0.5},
V=sorted({k for d in R for k in d}-{''})
s=dict(zip(V,n.linalg.lstsq([[d.get(v,0)for v in V]for d in R],[d['']for d in R])[0]))
print(s["SHOVEL"],s["X"])
