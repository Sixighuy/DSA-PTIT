t = int(input())
for _ in range(t):
    n, k = map(int,input().split())
    x = list(map(int,input().split()))
    i = k - 1
    while i>=0 and x[i] == n - k + i + 1:
        i = i - 1
    if i>=0:
        x[i] = x[i] + 1
        j = i + 1
        while j < k:
            x[j] = x[j-1] + 1
            j = j + 1
    else:
        for idx in range(k):
            x[idx] = idx + 1
    print(*x)
