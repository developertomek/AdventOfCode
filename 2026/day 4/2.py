import collections 
from functools import cache
import os

file_path = os.path.join('./', 'input.txt')
# file_path = os.path.join('./', 'test.txt')
lines = open(file_path, 'r').read().split()
line = "".join(lines)

total = 0


L = len(line)

# now its only one long line so dont need to iterate

for l in range(1, L + 1):

    slot = [''] * (l + 1)
    is_collision = False

    for i in range(len(line)):
        if line[i] != '?':
            if not slot[i % l]:
                slot[i % l] = line[i]
                continue
            elif slot[i % l] != line[i]:
                is_collision = True
                break

    if not is_collision:
        total += l
        break


                
print(total)
