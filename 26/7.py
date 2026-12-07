import numpy
R,b=[],[]
for i in open(0):
    a,*i=i.split();L=len(i)
    if L==3:R+={a:1},;b+=eval(i[2]),
    if L==4:R+={a:1,i[3]:-1},;b+=eval(i[1]),
    if L==5:R+={a:1,i[2]:-0.5,i[4]:-0.5},;b+=(0,0),
V={0}.union(*R)
s=dict(zip(V,numpy.linalg.lstsq([[d.get(v,0)for v in V]for d in R],b)[0]))
print(s["SHOVEL"],s["X"])
