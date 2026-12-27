from itertools import permutations
n = int(input())
x = list(map(int,input().split()))
x.sort()
for p in permutations(x):
    print(*p)
