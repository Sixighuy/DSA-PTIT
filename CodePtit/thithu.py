t = int(input())
for _ in range(t):
    gray = input().strip()
    nhiphan = gray[0]
    for i in range(1,len(gray)):
        if gray[i] == nhiphan[i-1]:
            nhiphan+="0"
        else:
            nhiphan+="1"
    print(nhiphan)