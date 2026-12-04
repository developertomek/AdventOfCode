import collections 
from functools import cache
import os

file_path = os.path.join('./', 'input.txt')
# file_path = os.path.join('./', 'test.txt')
lines = open(file_path, 'r').read().splitlines()

total = 0

for line in lines:
    L = len(line)

    #how many instructions i need
    for l in range(1, L + 1):

        # check positions is there collision eg 2 characters at % l position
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
