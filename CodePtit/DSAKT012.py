n, s = map(int,input().split())
x = list(map(int,input().split()))
x.sort(reverse=True)
ans = n + 1
def thu(i,tong,dem):
    global ans
    if tong==s:
        if dem < ans:
            ans = dem
        return
    if tong > s or i == n or dem >= ans:
        return
    
