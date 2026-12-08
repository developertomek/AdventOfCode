import collections 
from functools import cache
import os

file_path = os.path.join('./', 'input.txt')
# file_path = os.path.join('./', 'test.txt')
file = open(file_path, 'r').read().splitlines()

def handle_sign(s):
    if '+' in s:
        s = s.split('+')
        return int(s[1])
    if '-' in s:
        s = s.split('-')
        return int(s[1]) * -1


d = {}
not_handled = set()

def handle_instructions(s):
    line = s.split(' ')
    start_point = line[0] 

    if 'at' in line:
        line = line[-1].split(',')
        cord = (int(line[0]), int(line[1]))
        d[start_point] = cord

    elif 'from' in line:
        from_point = line[-1]
        line = line[-3].split(',')
        cord = (handle_sign(line[0]), handle_sign(line[1]))

        if from_point in d:
            d[start_point] = (d[from_point][0] + cord[0], d[from_point][1] + cord[1])
            if s in not_handled:
                not_handled.remove(s)
        else:
            if s not in not_handled:
                not_handled.add(s)

    else:
        point1 = line[-3]
        point2 = line[-1]

        if point1 in d and point2 in d:
            c1 = d[point1]
            c2 = d[point2]

            d[start_point] = ((c1[0] + c2[0]) // 2, (c1[1] + c2[1]) // 2)
            if s in not_handled:
                not_handled.remove(s)
        else:
            if s not in not_handled:
                not_handled.add(s)



for l in file:
    handle_instructions(l)

while 'SHOVEL' not in d:
    instructions = list(not_handled)
    for l in instructions:
        handle_instructions(l)

if 'SHOVEL' in d:
    print(d['SHOVEL'])