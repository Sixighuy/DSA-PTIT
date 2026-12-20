from itertools import product
n = int(input())
for i in product([0,1],repeat=n):
    if i == i[::-1]:
        print(*i)