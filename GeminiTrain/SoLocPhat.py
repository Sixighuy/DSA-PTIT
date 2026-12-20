from itertools import product
t = int(input())
for i in range(1, t+1):
    res = []
    n = int(input())
    for p in product(['6','8'],repeat = n):
        s = ''.join(p)
        if s[0] == '8' and s[-1] == '6' and '88' not in s:
            res.append(s)
        print('\n'.join(res))