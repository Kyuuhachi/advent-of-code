I=list(open(0))
S=set()
for A in range(len(I)):
	for C in range(len(I[A])):
		if I[A][C]=='#':S.add((A+C*1j))
L=M=0
for a in S:
	for b in S:
		d=(b-a)*1j
		if(a+d)in S and(b+d)in S and d.real>0:L+=d.imag==0;M+=d.imag>=0
print(L,M)
