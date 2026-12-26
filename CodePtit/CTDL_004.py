from itertools import combinations
n,k = map(int,input().split())
x = list(map(int,input().split()))
count = 0
for p in combinations(x,k):
    if list(p) == sorted(p):
        count += 1
print(count)