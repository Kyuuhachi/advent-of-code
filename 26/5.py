I=open(0).read().split()
def f(i,n):return int(
 str(n)+i[1]if i[2]==']'else
 n*int(i[2])if i[1]=='*'else
 n//int(i[2])if i[1]=='/'else
 str(n).replace(*i[1::3])if i[3]=='>'else
 f"{n:o}"if i[1]=='o'else
 n//10)
S={0}
for i in range(12):
 S={f(i,n)for i in I for n in S if f(i,n)<1e4}
 if i%8==3:print(sum(S))
