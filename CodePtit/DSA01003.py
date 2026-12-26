import sys

a = list(map(int, sys.stdin.read().split()))
t = a[0]
pos = 1

for _ in range(t):
    n = a[pos]
    b = a[pos + 1:pos + n + 1]
    pos += n + 1

    i = n - 2
    while i >= 0 and b[i] > b[i + 1]:
        i -= 1

    if i >= 0:
        j = n - 1
        while b[j] < b[i]:
            j -= 1
        b[i], b[j] = b[j], b[i]

    b[i + 1:] = b[i + 1:][::-1]
    print(*b)