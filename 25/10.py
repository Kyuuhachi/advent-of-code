import numpy as np

def F(V,i=0):
 if i==len(B):
  if(V&1).any():return 1e9
  if(V==0).all():return 0
  return 2*F(V>>1)

 r1=F(V,i+1)
 W=V-B[i]
 if(W<0).any():return r1
 return min(r1,1+F(W,i+1))

n=m=0
for L in open(0):
 P,*Q,R=L.split()
 A=(np.array([*P][1:-1])<'.').astype(int)
 C=np.array(eval(R[1:-1]+","))
 B=np.zeros((len(Q),len(C)),dtype=int)
 for q,b in zip(Q,B):b[[*eval(q[1:-1]+",")]]=1
 print(A)
 M=np.arange(1<<len(B))[:,None]>>np.arange(len(B))&1
 n+=M[(M@B%2==A).all(axis=1)].sum(axis=1).min()
 print(C)
 m+=F(C)

print(n,m)
