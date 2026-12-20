from itertools import permutations
t = int(input())
for _ in range(t):
    s = input()
    x = [s[0]]
    for i in range(len(s) - 1):
        i = i + 1
        x.append(s[i])
    ketqua = []    
    for p in permutations(x):
        s = ''.join(p)
        ketqua.append(s)
    print(" ".join(ketqua))