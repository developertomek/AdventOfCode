import os

file_path = os.path.join('./', 'input.txt')
lines = open(file_path, 'r').read().splitlines()

d = set()
for y, line in enumerate(lines):
    for x, field in enumerate(line):
        if field == '#':
            d.add((x, y))

trees = list(d)
total = 0

for i in range(len(trees)):
    x1, y1 = trees[i]
    for j in range(len(trees)):
        if i == j:
            continue
        x2, y2 = trees[j]

        dx = x2 - x1
        dy = y2 - y1

        p3 = (x1 - dy, y1 + dx)
        p4 = (x2 - dy, y2 + dx)

        if p3 in d and p4 in d:
            total += 1

print(total // 4)