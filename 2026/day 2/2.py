from collections import Counter
import os

file_path = os.path.join('./', 'input.txt')
file = open(file_path, 'r').read().splitlines()

program = file[0]

c = Counter(program)
main = "roygbv"
order = "rvbgyo"
prev = 0
total = 0

for letter in order:
    d = main.index(letter) - prev
    if d <= 0:
        d += 6
    if c[letter] > 0:
        total += d
    if c[letter] > 1:
        total += 6 * (c[letter] - 1)
    if c[letter] > 0:
        prev = main.index(letter)
print(total)