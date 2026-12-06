M={}
for i in open(0).read().split():
 a,B=i.split("-")
 for b in B.split(","):
  M.setdefault(a,set()).add(b)
  M.setdefault(b,set()).add(a)
S={*M}
while len(S)>1:
 S={k for k in S if len(S&M[k])>2}
print(*S)
