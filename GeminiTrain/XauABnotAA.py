from itertools import product
t = int(input())
for i in range(1, t + 1):
    res = []
    n = int(input())
    for p in product('AB', repeat = n):
        s = ''.join(p)
        if 'AA' not in s:
            res.append(s)
    print('\n'.join(res))