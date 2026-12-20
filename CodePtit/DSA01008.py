from itertools import product
t = int(input())
for _ in range(t):
    n, k =map(int,input().split())
    for p in product(['0','1'],repeat=n):
        s = ''.join(p)
        if s.count('1') == k:
            print(s)