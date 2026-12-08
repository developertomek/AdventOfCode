
import os
from fractions import Fraction

file_path = os.path.join('./', 'input.txt')
# file_path = os.path.join('./', 'test.txt')
instructions = open(file_path, 'r').read().splitlines()

points = set()

for s in instructions:
    line = s.split()
    points.add(line[0])

    if 'from' in line:
        points.add(line[-1])
    elif 'between' in line:
        points.add(line[-3])
        points.add(line[-1])

points = sorted(points)

idx = {}
for i, p in enumerate(points):
    idx[p] = (2 * i, 2 * i + 1)

n = len(points)
equations = []

def add_eq(coeff, value):
    row = [Fraction(0) for _ in range(2 * n + 1)]
    for i, v in coeff.items():
        row[i] = Fraction(v)
    row[-1] = Fraction(value)
    equations.append(row)


for s in instructions:
    line = s.split()
    p = line[0]
    px, py = idx[p]

    if 'at' in line:
        x, y = map(int, line[-1].split(','))
        add_eq({px: 1}, x)
        add_eq({py: 1}, y)

    elif 'from' in line:
        dx, dy = map(int, line[-3].split(','))
        rx, ry = idx[line[-1]]

        add_eq({px: 1, rx: -1}, dx)
        add_eq({py: 1, ry: -1}, dy)

    elif 'between' in line:
        ax, ay = idx[line[-3]]
        bx, by = idx[line[-1]]

        add_eq({px: 2, ax: -1, bx: -1}, 0)
        add_eq({py: 2, ay: -1, by: -1}, 0)


pivot_cols = []
row = 0

for col in range(2 * n):
    pivot = next(
        (r for r in range(row, len(equations))
         if equations[r][col] != 0),
        None
    )

    if pivot is None:
        continue

    equations[row], equations[pivot] = (
        equations[pivot], equations[row]
    )

    divisor = equations[row][col]
    equations[row] = [v / divisor for v in equations[row]]

    for r in range(len(equations)):
        if r != row and equations[r][col] != 0:
            factor = equations[r][col]
            equations[r] = [
                equations[r][j] - factor * equations[row][j]
                for j in range(2 * n + 1)
            ]

    pivot_cols.append(col)
    row += 1

    if row == len(equations):
        break


for r in equations:
    if all(v == 0 for v in r[:-1]) and r[-1] != 0:
        print("Inconsistent equations!")
        raise SystemExit


x_col, y_col = idx['X']

def get_value(col):
    if col not in pivot_cols:
        return None

    r = pivot_cols.index(col)

    if any(
        equations[r][c] != 0
        for c in range(2 * n)
        if c not in pivot_cols
    ):
        return None

    return equations[r][-1]


x = get_value(x_col)
y = get_value(y_col)

if x is None or y is None:
    print("X is not uniquely determined")
    print("X coordinate:", x)
    print("Y coordinate:", y)
else:
    print("X:", x, y)
