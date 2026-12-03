I=open(L:=0,'rb').read()
S={divmod(i,I.find(10)+1)for i,c in enumerate(I)if c&1}
for a,b in S:
	for c,d in S:
		p=d-b;q=a-c
		if p>0 and{(a+p,b+q),(c+p,d+q)}<S:L+=(q==0)+(q>=0)*1j
print(L)
