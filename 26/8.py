I,B,C=open(0).read().split()[1::3]
g=lambda a:g((k:=int((8*(b:=a-len(I))+8)**.5)-1>>1)*(k+5)//2-b)if a>=len(I)else I[a]
print(''.join(g(P+int(B)-1)for P in range(int(C))))
print(''.join(g(P+int(B)-1+100_000_000_000_000)for P in range(int(C))))
