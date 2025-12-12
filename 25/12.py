import re
for B in open(n:=0):
 if 'x' in B:
  w,h,*s=map(int,re.findall('\\d+',B))
  n+=7*sum(s)<w*h
print(n)
