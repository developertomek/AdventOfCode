import os
from collections import deque

file_path = os.path.join('./', 'input.txt')
# file_path = os.path.join('./', 'test.txt')

file = open(file_path, 'r').read().splitlines()

# Build graph
graph = {}

for line in file:
    if not line.strip():
        continue

    a, b = line.split('-')
    a = int(a)
    neighbors = list(map(int, b.split(',')))

    graph.setdefault(a, set())

    for n in neighbors:
        graph[a].add(n)
        graph.setdefault(n, set()).add(a)


# BFS distances
def bfs(start):
    dist = {start: 0}
    queue = deque([start])

    while queue:
        node = queue.popleft()

        for nxt in graph[node]:
            if nxt not in dist:
                dist[nxt] = dist[node] + 1
                queue.append(nxt)

    return dist


d1 = bfs(1)
d2 = bfs(2)
d3 = bfs(3)

# Known coordinates
anchors = {
    1: (47, 30),
    2: (29, 59),
    3: (56, 35)
}

# Generate possible coordinates for each node
candidates = {}

for node in graph:
    a = d1[node]
    b = d2[node]
    c = d3[node]

    possible = set()

    min_x = max(0, 47 - a, 29 - b, 56 - c)
    max_x = min(47 + a, 29 + b, 56 + c)

    min_y = max(0, 30 - a, 59 - b, 35 - c)
    max_y = min(30 + a, 59 + b, 35 + c)

    for x in range(min_x, max_x + 1):
        for y in range(min_y, max_y + 1):

            if (
                abs(x - 47) + abs(y - 30) == a
                and abs(x - 29) + abs(y - 59) == b
                and abs(x - 56) + abs(y - 35) == c
            ):
                possible.add((x, y))

    candidates[node] = possible


changed = True

while changed:
    changed = False

    for node in graph:
        for nxt in graph[node]:

            valid_node = {
                p for p in candidates[node]
                if any(
                    abs(p[0] - q[0]) + abs(p[1] - q[1]) == 1
                    for q in candidates[nxt]
                )
            }

            valid_nxt = {
                q for q in candidates[nxt]
                if any(
                    abs(p[0] - q[0]) + abs(p[1] - q[1]) == 1
                    for p in candidates[node]
                )
            }

            if valid_node != candidates[node]:
                candidates[node] = valid_node
                changed = True

            if valid_nxt != candidates[nxt]:
                candidates[nxt] = valid_nxt
                changed = True


answer = candidates[2026]

if len(answer) == 1:
    print("Answer:", next(iter(answer)))