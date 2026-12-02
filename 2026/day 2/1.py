import os

file_path = os.path.join('./', 'input.txt')
file = open(file_path, 'r').read().splitlines()

program = file[0]

main = "roygbv"
total = 0
prev = 0

for p in program:
    current = main.index(p)
    if current > prev:
        total += current - prev
    else:
        total += (6 + current) - prev
    prev = current
print(total)