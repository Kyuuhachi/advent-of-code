from numpy import*;r=arange

def F(*V):
 if(V in D)<1:
  W=V-M@B
  D[V]=min([sum(M[i])+2*F(*W[i]//2)for i in where(all(~W&(W>=0),1))[0]],initial=1e9)
 return D[V]

for L in open(n:=0):
 [_,*P,_],*Q,R=L.split()
 B=array([bincount(eval(q[1:-1]+","),minlength=len(P))for q in Q])
 M=r(1<<len(B))[:,None]>>r(len(B))&1
 D={(*B[0]*0,):0}
 n+=min(M[all(M@B%2==less(P,'.'),1)].sum(1))+F(*eval(R[1:-1]+","))*1j

print(n)
