t = int(input())
for _ in range(t):
    n = int(input())
    a = list(map(int,input().split()))
    rows = [a[:]]
    while len(a) > 1:
        b = []
        for i in range(len(a) - 1):
            b.append(a[i] + a[i + 1])
        a = b
        rows.append(a[:])
    rows.reverse()
    for r in rows:
        print("["+ " ".join(map(str,r)) + "]",end = " ")
    print()
    