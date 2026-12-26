from itertools import permutations
n, a = map(int,input().split())
x =[]
i = 0
for _ in range(n):
    i = i + 1
    if i != a:
        x.append(str(i))
for p in permutations(x):
    s =" ".join(p)
    print(str(a) + " " + s)