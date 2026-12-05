import collections 
from functools import cache
import os

file_path = os.path.join('./', 'input.txt')
# file_path = os.path.join('./', 'test.txt')
btns = open(file_path, 'r').read().split()
        

def handle_btn(btn, curr_val: str) -> int:
    res = 0
    if len(btn) == 3:
        if int(curr_val) == 0:
            res = int(btn[1])
        else:
            res = int(curr_val+btn[1])
    
    elif '*' in btn:
        res = int(curr_val) * int(btn[2])
    
    elif '/' in btn:
        if int(curr_val) == 0:
            res = 0
        else:
            res = int(curr_val) // int(btn[2])
    
    elif '->' in btn:
        s = ""
        for c in curr_val:
            if c == btn[1]:
                s += btn[4]
            else:
                s += c
        res = int(s)
    
    elif 'oct' in btn:
        res = int(oct(int(curr_val))[2:])
    
    elif 'bksp' in btn:
        if len(curr_val) == 1:
            res = 0
        elif len(curr_val) == 2:
            res = int(curr_val[0])
        else:
            new_v = curr_val[0:-1]
            res = int(new_v)

    if res > 9999:
        return int(curr_val)
    return res


visited = set()
q = collections.deque([0])

while q:
    curr = q.popleft()
    for btn in btns:
        nxt = handle_btn(btn, str(curr))
        if nxt not in visited:
            visited.add(nxt)
            q.append(nxt)

total = 0


for el in visited:
    total += el
                
print(total)
