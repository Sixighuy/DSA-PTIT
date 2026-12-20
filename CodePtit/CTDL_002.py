from itertools import product
n, k = map(int,input().split())
a = list(map(int,input().split()))
cnt = 0
for p in product([0,1],repeat = n):
    sub=[]
    for i in range(n):
        if p[i] == 1:
            sub.append(a[i])
    if sum(sub) == k:
        cnt +=1
        print(*sub)
print(cnt)