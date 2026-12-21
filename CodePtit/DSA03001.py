tien =[1000,500,200,100,50,20,10,5,2,1]
t = int(input())
for _ in range(t):
    n = int(input())
    cnt = 0
    for c in tien:
        cnt += n//c
        n = n % c
    print(cnt)