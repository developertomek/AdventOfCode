import collections 
from functools import cache
import os
import math

file_path = os.path.join('./', 'input.txt')
# file_path = os.path.join('./', 'test.txt')
file = open(file_path, 'r').read().splitlines()


seed = file[0].split(' ')[1]
start = int(file[1].split(' ')[-1]) + 100000000000000
length = int(file[2].split(' ')[-1])

def char_at(pos: int) -> str:
    while pos >= len(seed):
        rem = pos - len(seed)
        n = (math.isqrt(8 * rem + 1) + 1) // 2
        prev_len = len(seed) + (n - 1) * n // 2
        k = pos - prev_len
        pos = 2 * n - 2 - k
    return seed[pos]


password = "".join(char_at(i) for i in range(start - 1, start - 1 + length))
print(password, 'pass')
