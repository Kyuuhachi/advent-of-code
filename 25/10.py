from numpy import*;r=arange
from functools import*

for L in open(n:=0):
 [_,*P,_],*Q,R=L.split()
 B=[bincount(eval(q[1:-1]+","),minlength=len(P))for q in Q]
 M=r(1<<len(B))[:,None]>>r(len(B))&1
 F=cache(lambda*V:any(V,*[W:=V-M@B][1:])and min([sum(M[i])+2*F(*W[i]//2)for i in where(all(~W&(W>=0),1))[0]]+[1e9]))
 n+=min(M[all(M@B%2^less('#',P),1)].sum(1))+F(*eval(R[1:-1]+","))*1j

print(n)
