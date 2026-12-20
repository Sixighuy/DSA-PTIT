import sys
from itertools import permutations

n = int(input())

elements = []
for i in range(n):
    elements.append(i + 1)

lines = []
counter = 0
for perm in permutations(elements):
    counter = counter + 1
    perm_text = " ".join(str(x) for x in perm)
    lines.append(f"{counter}: {perm_text}")

sys.stdout.write("\n".join(lines) + "\n")
