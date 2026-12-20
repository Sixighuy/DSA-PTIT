import math
from itertools import combinations
def is_prime(num):
    if num < 2: return False
    else:
        for i in range(2,int(math.sqrt(num)) + 1):
            if num % i == 0:return False
    return True
n, k = map(int,input().split())
x = []
for i in range(n):
    i = i + 1
    x.append(str(i))
stt = 0
for p in combinations(x,k):
    stt +=1
    if is_prime(stt):
        s = " ".join(p)
        print(f"{stt}: {s}" )        
