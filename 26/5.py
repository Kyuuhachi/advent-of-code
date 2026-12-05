I=open(0).read().split()
def f(i,n):
 if i[2]==']':return int(str(n)+i[1])
 if i[1]=='*':return n*int(i[2])
 if i[1]=='/':return n//int(i[2])
 if i[3]=='>':return int(str(n).replace(*i[1::3]))
 if i[1]=='o':return int(f"{n:o}")
 if i[1]=='b':return n//10
S=G={0}
for _ in"a"*3:
 S={f(i,n)for i in I for n in S}
print(sum(S))
while G!=S:
 G,S=S,{f(i,n)for i in I for n in S if f(i,n)<1e4}
print(sum(S))
