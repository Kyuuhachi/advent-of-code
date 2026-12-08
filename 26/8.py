I,B,C=open(0).read().split()[1::3]
def g(a):
 while a>=len(I):
  q=len(I)
  k=0
  while a>q+k:k+=1;q+=k
  a=2*k+q-a
 return I[a]

print(''.join(g(P+int(B)-1)for P in range(int(C))))
print(''.join(g(P+int(B)-1+100_000_000_000_000)for P in range(int(C))))
