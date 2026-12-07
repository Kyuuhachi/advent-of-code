import numpy
R,b=[],[]
for i in open(0):
    a,*i=i.split();L=len(i)
    q,r=({},i[2])if L<4 else({i[3]:-1},i[1])if L<5 else({i[2]:-0.5,i[4]:-0.5},"0,0")
    R+=q|{a:1},;b+=eval(r),
K="SHOVEL","X"
print(numpy.linalg.lstsq([[d.get(v,0)for v in[*K,*{0}.union(*R)-{*K}]]for d in R],b)[0][:2])
