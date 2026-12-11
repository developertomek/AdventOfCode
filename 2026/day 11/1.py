import collections 
from functools import cache
import os

file_path = os.path.join('./', 'input.txt')
# file_path = os.path.join('./', 'test.txt')
file = open(file_path, 'r').read().splitlines()

acc = 2026

print(file)

for line in file:
    W = line.split()
    do_line = True

    if 'if' in line:
        if '>' in line:
            do_line = acc > int(W[-1])
        else:
            do_line = acc < int(W[-1])

    if do_line:
        if '+' in line:
            acc += int(W[4])
        elif '-' in line:
            acc = int(W[2]) - acc

print(acc)
        