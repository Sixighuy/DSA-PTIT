from itertools import combinations
t = int(input())
for _ in range(t):
    n, k = map(int,input().split())
    h =tuple(map(int,input().split()))
    x=[]
    tap =[]
    for i in range(1,n+1):
        x.append(i)
    for p in combinations(x,k):
        tap.append(p)
    for i in range(0, len(tap)):
        if h == tap[i]:
            print(*tap[i-1])
            break
    
    