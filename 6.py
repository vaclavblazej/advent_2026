from collections import defaultdict
from sys import stdin

graph=defaultdict(list)

for line in stdin:
    f, ts = line.split('-')
    f = int(f)
    tt = [int(w) for w in ts.split(',')]
    # print(f, tt)
    for t in tt:
        graph[f].append(t)
        graph[t].append(f)
# print(graph)

degrees = {}
for k, v in graph.items():
    degrees[k] = len(v)
# print(degrees)

# find one side
corner = next(c for c, w in degrees.items() if w<=2)
current = corner
previous = corner
side = [current]
while True:
    another_one = next(w for w in graph[current] if degrees[w] <= 3 and w != previous)
    previous = current
    current = another_one
    side.append(current)
    if degrees[current] <= 2:
        break
# find everything
N = len(side)
grid = [side]
seen = set(side)
for i in range(N-1):
    next_side = []
    for j in range(N):
        next_side.append(next(w for w in graph[side[j]] if w not in seen))
    side = next_side
    grid.append(side)
    for s in side:
        seen.add(s)

for y, w in enumerate(grid):
    for x, j in enumerate(w):
        if j in [1,2,3,2026]:
            print(j, x, y)



print('N:', N)

# for r in to_remove:
#     for w in graph[r]:
#         if w in degrees:
#             degrees[w] -= 1
#     degrees.pop(r)
#     print(r)
# if len(degrees) <= 1:
#     print(degrees)
#
#
