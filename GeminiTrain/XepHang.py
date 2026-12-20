from itertools import permutations
n = int(input())
a = input().split()
x = input().strip()
a.remove(x)
a.sort()
for p in permutations(a):
    print(*p,x) 