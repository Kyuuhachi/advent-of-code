import numpy
R,b,*V=[],[],"SHOVEL","X"
for i in open(0):a,*i=i.split();q,r=[*i,({i[2]:1,i[-1]:1},"0,0"),({i[-1]:2},i[1]),({},i[2])][5];R+=q|{a:-2},;b+=eval(r),;V+=*q,a
print(numpy.linalg.lstsq([[d.get(v,0)for v in V]for d in R],b)[0][:2]*-4)
