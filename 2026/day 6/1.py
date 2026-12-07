import collections 
from functools import cache
import os

file_path = os.path.join('./', 'input.txt')
# file_path = os.path.join('./', 'test.txt')
file = open(file_path, 'r').read().splitlines()

def load_graph(lines: list[str]) -> dict[str, set[str]]:
    graph: dict[str, set[str]] = collections.defaultdict(set)

    for line in lines:
        line = line.strip()
        if not line:
            continue

        node, neighbors_part = line.split("-", 1)
        node = node.strip()
        neighbors = [n.strip() for n in neighbors_part.split(",") if n.strip()]

        for neighbor in neighbors:
            graph[node].add(neighbor)
            graph[neighbor].add(node)

    return graph


def find_center_light(lines: list[str]) -> str:
    graph = load_graph(lines)

    while len(graph) > 1:
        border_nodes = [node for node, neighbors in graph.items() if len(neighbors) < 4]

        if not border_nodes:
            break

        border_set = set(border_nodes)

        for node in border_nodes:
            del graph[node]

        for neighbors in graph.values():
            neighbors -= border_set

    return next(iter(graph))

print(find_center_light(file))
