t = int(input())
for _ in range(t):
    x = list(input().strip())
    i = len(x) - 1
    while i >=0 and x[i] == '1':
        x[i] = '0'
        i -=1
    if i >=0 :
        x[i] = '1'
    print(''.join(x))
