for B in open(n:=0):
 if 'x' in B:n+=int(B[:2])*int(B[3:5])>7*sum(map(int,B[6:].split()))
print(n)
