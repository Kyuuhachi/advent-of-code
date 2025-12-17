from numpy import*;r=arange

def F(*V):
 if V not in D:
  W=[V]-M@B
  K=~((W&1)|(W<0)).any(1)
  D[V]=min([m.sum()+2*F(*w//2)for m,w in zip(M[K],W[K])])if K.any()else 1e9
 return D[V]

for L in open(n:=0):
 P,*Q,R=L.split()
 A=array([*P][1:-1])<'.'
 B=array([bincount(eval(q[1:-1]+","),minlength=len(A))for q in Q])
 M=r(1<<len(B))[:,None]>>r(len(B))&1
 D={(*A*0,):0}
 n+=M[(M@B%2==A).all(1)].sum(1).min()+F(*eval(R[1:-1]+","))*1j

print(n)
