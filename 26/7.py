import numpy
E=lambda a:eval(a)
R,b=[],[]
for i in open(0):
    a,*i=i.split()
    if len(i)==3:R+={a:1},;b+=E(i[2]),
    if len(i)==4:R+={a:1,i[3]:-1},;b+=E(i[1]),
    if len(i)==5:R+={a:1,i[2]:-0.5,i[4]:-0.5},;b+=(0,0),
V=sorted({k for d in R for k in d})
s=dict(zip(V,numpy.linalg.lstsq([[d.get(v,0)for v in V]for d in R],b)[0]))
print(s["SHOVEL"],s["X"])
