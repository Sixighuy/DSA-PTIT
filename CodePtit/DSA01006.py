from itertools import permutations
t =int(input())
for _ in range(t):
    n = int(input())
    x = [str(n)]
    for _ in range(n - 1):
        n = n - 1
        x.append(str(n))
    ketqua=[]
    for p in permutations(x):
        s = ''.join(p)
        ketqua.append(s)
    print(" ".join(ketqua))
