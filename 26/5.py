I=open(0).read().split()
f=lambda i,n:int(
n*int(i[2])if'*'in i else
n//int(i[2])if'/'in i else
str(n).replace(*i[1::3])if'>'in i else
[str(n)+i[1],0,f"{n:o}",n//10][len(i)-3]
)
S={0}
for i in range(12):
 S={f(i,n)for i in I for n in S if f(i,n)<1e4}
 if i%8==3:print(sum(S))
