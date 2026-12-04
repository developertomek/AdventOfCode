import collections 
from functools import cache
import os

file_path = os.path.join('./', 'input.txt')
lines = open(file_path, 'r').read().splitlines()

d = set()
all_y = collections.defaultdict(list)
all_x = collections.defaultdict(list)


for y,line in enumerate(lines):
    for x,field in enumerate(line):
        if field == '#':
            d.add((x, y))
            all_x[x].append(y)
            all_y[y].append(x)


def check(x):
    Y = list(all_x[x])
    res = 0

    for i in range(len(Y)-1):
        y1 = Y[i]
        for j in range(i+1, len(Y)):
            y2 = Y[j]

            #calculate vertical line distance
            distance = abs(y1 - y2)

            new_cords = x + distance
            
            # and search for horizontal 
            if new_cords in all_x:

                if new_cords in all_y[y1] and new_cords in all_y[y2]:
                    res += 1
    return res

total = 0
for el, arr in all_x.items():
    total += check(el)


print(total)