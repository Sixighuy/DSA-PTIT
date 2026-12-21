t = int(input())
for _ in range(t):
    x = list(input().strip())
    k = len(x) - 1
    while k >= 0 and x[k] == "0":
        x[k] = "1"
        k -= 1
    if k>=0:
        x[k] = '0'
    print(''.join(x))
