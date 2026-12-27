t=int(input())
for _ in range(t):
    nhiphan =input().strip()
    gray=nhiphan[0]
    for i in range(1,len(nhiphan)):
        if nhiphan[i] == nhiphan[i-1]:
            gray+="0"
        else:
            gray+="1"
    print(gray)