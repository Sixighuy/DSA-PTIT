from itertools import product
n, k = map(int,input().split())
so = 0
ket_qua = []
for p in product(["A","B"], repeat= n):
    s ="".join(p).split("B")
    if s.count("A"*k) == 1:
        so +=1 
        ket_qua.append("".join(p))
print(so)
for i in ket_qua:
    print(i)
