I=open(0).read().split()
S={0}
for i in range(12):
 S={y for i in I for n in S for y in[int(
n*int(i[2])if'*'in i else
n//int(i[2])if'/'in i else
str(n).replace(*i[1::3])if'>'in i else
[str(n)+i[1],0,f"{n:o}",n//10][len(i)-3]
)]if y<1e4}
 if i%9==2:print(sum(S))
