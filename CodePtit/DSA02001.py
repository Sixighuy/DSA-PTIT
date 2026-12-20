t = int(input())
for _ in range(t):
    n = int(input())
    x = list(map(int,input().split()))
    while len(x) > 1:
        print("[" + " ".join(map(str,x)) + "]")
        b = []
        for i in range(len(x) - 1):
            b.append(x[i] + x[i +1])
        x = b
    print("[" + " ".join(map(str,x)) +"]")