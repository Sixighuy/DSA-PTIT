from itertools import product
for p in product(['1', '2', '3'], repeat = 2):
    print(''.join(p))