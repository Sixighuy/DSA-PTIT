from itertools import combinations
t = int(input())
for _ in range(t):
    n, k = map(int,input().split())
    x = []
    for i in range(n):
        i = i + 1
        x.append(str(i))
    ketqua =[]
    for p in combinations(x,k):
        s ="".join(p)
        ketqua.append(s)
    print(" ".join(ketqua))
