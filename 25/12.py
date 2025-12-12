print(sum(int(B[:2])*int(B[3:5])>7*sum(map(int,B[6:].split()))for B in open(0)if'x'in B))
