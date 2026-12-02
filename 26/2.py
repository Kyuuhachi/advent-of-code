def f():
	A=0
	for b in I:A+=~(A+b)%6+1
	print(A)
*I,=map("rvbgyo".find,input())
f()
I.sort()
f()
