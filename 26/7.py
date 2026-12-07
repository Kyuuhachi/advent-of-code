import numpy
R,b=[],[]
for i in open(0):
    a,*i=i.split();L=len(i)
    if L<4:q,r={},eval(i[2])
    elif L<5:q,r={i[3]:-1},eval(i[1])
    else:q,r={i[2]:-0.5,i[4]:-0.5},(0,0)
    R+=q|{a:1},;b+=r,
V={0}.union(*R)
s=dict(zip(V,numpy.linalg.lstsq([[d.get(v,0)for v in V]for d in R],b)[0]))
print(s["SHOVEL"],s["X"])
