import collections 
from functools import cache
import os

file_path = os.path.join('./', 'input.txt')
file_path = os.path.join('./', 'test.txt')
btns = open(file_path, 'r').read().split()

def handle_btns(arr, val):
    curr = handle_btn(arr[0], str(val))
    curr = handle_btn(arr[1], str(curr))
    curr = handle_btn(arr[2], str(curr))
    return curr

def handle_btn(btn, curr_val: str) -> int:
    if len(btn) == 3:
        if int(curr_val) == 0:
            return int(btn[1])
        return int(curr_val+btn[1])
    elif '*' in btn:
        return int(curr_val) * int(btn[2])
    elif '/' in btn:
        if int(curr_val) == 0:
            return 0
        return int(curr_val) // int(btn[2])
    elif '->' in btn:
        s = ""
        for c in curr_val:
            if c == btn[1]:
                s += btn[4]
            else:
                s += c
        return int(s)
    elif 'oct' in btn:
        return int(oct(int(curr_val))[2:])
    elif 'bksp' in btn:
        if len(curr_val) == 1:
            return 0
        if len(curr_val) == 2:
            return int(curr_val[0])
        new_v = curr_val[0:-1]
        return int(new_v)


visited = set()
v = 0
for b in btns:
    for b2 in btns:
        for b3 in btns:
            v = handle_btns([b, b2, b3], "0")
            visited.add(v)

total = 0


for el in visited:
    total += el
                
print(total)
