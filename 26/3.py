I=open(L:=0,'rb').read()
S={divmod(i,I.find(10)+1)for i,c in enumerate(I)if c&1}
print(sum(complex(a==c,a>=c)*(d<b)*({(a+d-b,b+a-c),(c+d-b,d+a-c)}<S)for a,b in S for c,d in S))
