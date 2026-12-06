M={}
G=M.setdefault
for i in open(0):
 a,*B=eval(i.replace(*"-,"))
 for b in B:G(a,{a}).add(b);G(b,{b}).add(a)
S={*M}
for K in M:
 S={k for k in S if len(S&M[k])%4<2};d=[0]*2027;q=[(K,1)]*(len(M[K])<4)
 for k,x in q:
  if 0==d[k]:d[k]=x;q+=[(v,x+1)for v in M[k]]
 _,r,_,s,*_,t=d;s-r+4 or(P:=t-r);s-r-14 or(Q:=t-r)
print(*S,47+(Q-P)//2,30+(Q+P)//2)
