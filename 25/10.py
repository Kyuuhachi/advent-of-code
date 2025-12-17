import numpy as np
from collections import Counter

def F(V):
 if(*V,)not in D:
  if(V==0).all():return 0
  W=V[None,:]-M@B
  K=((W&1==0)&(W>=0)).all(axis=1)
  if(~K).all():return 1e9
  D[*V]=min(m.sum()+2*F(w//2)for m,w in zip(M[K],W[K]))
 return D[*V]

n=m=0
for L in open(0):
 P,*Q,R=L.split()
 A=(np.array([*P][1:-1])<'.').astype(int)
 C=np.array(eval(R[1:-1]+","))
 B=np.zeros((len(Q),len(C)),dtype=int)
 for q,b in zip(Q,B):b[[*eval(q[1:-1]+",")]]=1
 M=np.arange(1<<len(B))[:,None]>>np.arange(len(B))&1
 n+=M[(M@B%2==A).all(axis=1)].sum(axis=1).min()
 D={}
 m+=F(C)

print(n,m)
