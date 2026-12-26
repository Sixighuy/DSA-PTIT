from itertools import combinations
t = int(input())
for _ in range(t):
    n, k = map(int,input().split())
    x=["A"]
    for i in range(n - 1):
        i +=1
        x.append(chr(ord("A")+i))
    for p in combinations(x,k):
        print("".join(p))
    