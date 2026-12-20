from itertools import combinations
n, k = map(int,input().split())
a = list(map(int, input().split()))
a = sorted(set(a))
for p in combinations(a, k):
    if sum(p) % 2 ==0:
        print(*p)