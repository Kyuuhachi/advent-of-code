def f(I):
	A=0
	for b in I:A+=(-A-b)%6 or 6
	return A
*I,=map("rvbgyo".index,open(0).read()[:-1])
print(f(I), f(sorted(I)))
