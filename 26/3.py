I=open(0,'rb').read()
S={divmod(i,I.find(10)+1)for i,c in enumerate(I)if c&1}
L=M=0
for a,b in S:
	for c,d in S:
		p=d-b;q=a-c
		if{(a+p,b+q),(c+p,d+q)}<S and p>0:L+=q==0;M+=q>=0
print(L,M)
