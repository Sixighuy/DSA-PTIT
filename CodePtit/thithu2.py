from itertools import permutations
n = int(input())
x = []
for i in range(1, n +1):
    x.append(i)
for p in permutations(x):
    tong = 0
    for i in range(0, len(p)-1):
       tong = tong + p[i] - p[i+1]
    if tong>0:
        print(*p)
