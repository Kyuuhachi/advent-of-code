*A,B=open(0).read().split("\n\n")
A=[A.count('#')for A in A]
n=0
for B in B.splitlines():
 a,*b=B.split()
 w,h=map(int,a[:-1].split('x'))
 *b,=map(int,b)
 n+=sum([q*w for q,w in zip(A,b)])<w*h
print(n)
