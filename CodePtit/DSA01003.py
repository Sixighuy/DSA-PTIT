t = int(input())
for _ in range(t):
    n = int(input())
    x = list(map(int,input().split()))
    i = n - 2
    while i>=0 and x[i] >= x[i+1]:
        i-=1
    if i<0:
        x.reverse()
    else:
        j = n - 1
        while x[j] <= x[i]:
            j-=1
            x[i],x[j] = x[j],x[i]
        trai = i + 1
        phai = n - 1
        while trai < phai:
            x[trai],x[phai]=x[phai],x[trai]
            trai+=1
            phai-=1
    print(*x)