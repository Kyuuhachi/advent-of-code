I=open(0).read();S=0,
for i in range(12):S={y*(y<1e4)for
i in I.split()for n in S for y
in[int(n*int(i[2])if'*'in i else
n//int(i[2])if'/'in i else
str(n).replace(*i[1::3])if'>'in i
else[*i,n//10,f"{n:o}",0,str(n)+i[1]][6])]};i%9-2 or print(sum(S))
