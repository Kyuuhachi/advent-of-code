def f(I):
	A=0
	for b in I:
		A=(A+6-b)//6*6+b
	return A
*I,=map("roygbv".index,open(0).read()[:-1])
print(f(I), f(sorted(I,key=lambda a:-(a+6)%6)))
