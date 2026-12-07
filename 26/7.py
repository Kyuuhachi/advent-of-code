import numpy
R,b,*V=[],[],"SHOVEL","X"
for i in open(0):a,*i,C=i.split();q,r=[*i,({i[-2]:1,C:1},"0,0"),({C:2},i[1]),({},C)][4];R+=q|{a:-2},;b+=eval(r),;V+=*q,a
print(numpy.linalg.lstsq([[d.get(v,0)for v in V]for d in R],b)[0][:2]*-4)
