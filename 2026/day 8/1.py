import collections 
from functools import cache
import os

file_path = os.path.join('./', 'input.txt')
# file_path = os.path.join('./', 'test.txt')
file = open(file_path, 'r').read().splitlines()


seed = file[0].split(' ')[1]
start = int(file[1].split(' ')[-1])
length = int(file[2].split(' ')[-1])

letters = seed

i = 0
while len(letters) < start + length:
    letters += "".join(reversed(letters[i:1+i+i]))
    i += 1

password = letters[start-1:start + length-1]

print(password, 'pass')