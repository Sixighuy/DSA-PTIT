from itertools import permutations
t = int(input())
for _ in range(t):
    n = int(input())
    x = []
    for j in range(n):
        j = j + 1
        x.append(str(j))
    ketqua=[]
    for p in permutations(x):
        s ="".join(p)
        ketqua.append(s)
    print(" ".join(ketqua))