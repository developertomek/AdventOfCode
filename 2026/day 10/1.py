import collections 
from functools import cache
import os

file_path = os.path.join('./', 'input.txt')
# file_path = os.path.join('./', 'test.txt')
file = open(file_path, 'r').read().split('\n\n')

robots = []
shelters = []

for grid in file:
    r = []
    s = []
    for i,row in enumerate(grid.splitlines()):
        for j, ch in enumerate(row):
            if ch == '@':
                r.append((i,j))
            if ch == 'S':
                s.append((i, j))
    robots.append(r)
    shelters.append(s)

def solve(robot_start, shelters, grid):
    queue = collections.deque([(robot_start, 0)])
    visited = {robot_start}

    while queue:
        robot_pos, steps = queue.popleft()

        if robot_pos in shelters:
            return steps

        for dr, dc in ((-1,0), (1,0), (0,1), (0,-1)):
            nr, nc = robot_pos[0] + dr, robot_pos[1] + dc
            ntx = (nr, nc)
            if grid[nr][nc] != '#' and ntx not in visited:
                visited.add(ntx)
                queue.append((ntx, steps + 1))

robots_moves = []

for region in range(len(robots)):
    r = []
    for robot in robots[region]: 
        print(file[region])
        steps = solve(robot, shelters[region], file[region].splitlines())
        r.append(steps)
    robots_moves.append(r)

total = 1
for moves in robots_moves:
    total *= sum(moves)

print(total)