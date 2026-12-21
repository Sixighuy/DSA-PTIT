from itertools import permutations
c = input().strip()
na = {"A", "E"}
x = []
for i in range(ord("A"),ord(c) + 1):
    x.append(chr(i))
for p in permutations(x):
    ok = True
    for i in range(1,len(p) - 1):
        if p[i] in na and p[i+1] not in na and p[i-1] not in na:
            ok = False
    if ok:
        print("".join(p))