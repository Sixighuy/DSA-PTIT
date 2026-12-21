from itertools import product
t= int(input())
for _ in range(t):
    n = int(input())
    for p in product(["A","H"],repeat= n):
        s = "".join(p)
        if s[0] =="H" and "HH" not in s and s[-1] == "A":
            print(s)
