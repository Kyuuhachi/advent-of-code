def f(I):
	A=0
	for b in I:A+=(-A-b-1)%6+1
	return A
*I,=map("rvbgyo".find,input())
print(f(I),f(sorted(I)))
