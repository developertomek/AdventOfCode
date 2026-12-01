import collections
import os

file_path = os.path.join('./', 'input.txt')
file = open(file_path, 'r').read().splitlines()

d = collections.defaultdict(int)

for line in file:
    val = int(line)
    d[val] += 1

sorted_ids = sorted(d.items(), key=lambda el: el[1], reverse=True)

print(sorted_ids[-1][0] * sorted_ids[-2][0] * sorted_ids[-3][0])