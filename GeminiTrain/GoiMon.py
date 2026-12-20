from itertools import combinations_with_replacement
for p in combinations_with_replacement(['Tra', 'Sua', 'Cafe'],2):
    print(' '.join(p))
