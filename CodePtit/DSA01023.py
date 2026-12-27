from itertools import combinations
t =int(input())
for _ in range(t):
    n, k = map(int,input().split())
    h =tuple(map(int,input().split()))
    x=[]
    for i in range(1,n+1):
        x.append(i)
    so = 0
    for p in combinations(x,k):
        so += 1
        if p == h:
            print(so)
            break