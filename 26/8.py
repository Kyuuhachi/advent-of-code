I,B,C=open(0).read().split()[1::3]
def g(a):
 while a>=len(I):b=a-len(I);k=int((8*b+8)**.5)-1>>1;a=k*(k+5)//2-b
 return I[a]

print(''.join(g(P+int(B)-1)for P in range(int(C))))
print(''.join(g(P+int(B)-1+100_000_000_000_000)for P in range(int(C))))
