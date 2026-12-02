def f(I):
	A=0
	for b in I:A+=(b-A)%6 or 6
	return A
*I,=map(" oygbvr".index,open(0).read()[:-1])
print(f(I), f(sorted(I,key=lambda a:-a)))
