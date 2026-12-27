t = int(input())
for _ in range(t):
    n, k = input().split()
    k = list(k)
    i = len(k) - 2
    while i >=0 and k[i] >= k[i+1]:
        i-=1
    if i<0:
        print(n + " BIGGEST")
    else:
        j = len(k) - 1
        while k[j] <= k[i]:
            j-=1
        k[j],k[i]=k[i],k[j]
        trai = i+1
        phai = len(k) - 1
        while trai<phai:
            k[trai],k[phai] = k[phai],k[trai]
            trai +=1
            phai-=1
        print(n + " " + "".join(k))

    
