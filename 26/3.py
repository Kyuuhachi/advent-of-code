I=list(open(0))
S=set()
for A in range(len(I)):
	for C in range(len(I[A])):
		if I[A][C]=='#':S.add((A+C*1j))
L=M=0
for a in S:
	for b in S:
		d=(b-a)*1j
		if(a+d)in S and (b+d)in S:
			if d.real>0 and d.imag==0:L+=1
			if d.real>0 and d.imag>=0:M+=1
print(L,M)
