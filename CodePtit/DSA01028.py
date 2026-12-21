from itertools import combinations
n, k = map(int,input().split())
x = list(map(int,input().split()))
b = []
for i in x:
    if i not in b:
        b.append(i)
b.sort()
for p in combinations(b,k):
    xau=[]
    for i in p:
        xau.append(str(i))
    print(" ".join(xau))