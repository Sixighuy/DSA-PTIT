t = int(input())
for _ in range(t):
    n = int(input())
    a = list(map(int, input().split()))

    i = n - 2
    while i >= 0 and a[i] >= a[i + 1]:
        i -= 1

    if i < 0:
        a.reverse()
    else:
        j = n - 1
        while a[j] <= a[i]:
            j -= 1
        a[i], a[j] = a[j], a[i]
        trai = i + 1
        phai = n - 1
        while trai < phai:
            a[trai], a[phai] = a[phai], a[trai]
            trai += 1
            phai -= 1

    print(*a)
