import re
n=0
for B in open(0):
 if 'x' in B:
  w,h,*s=map(int,re.findall('\\d+',B))
  n+=7*sum(s)<w*h
print(n)
