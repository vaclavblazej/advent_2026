
from collections import deque
from sys import stdin

map = []
for line in stdin:
    map.append(line.strip())

start = []
end = set()
for y, line in enumerate(map):
    for x, c in enumerate(line):
        if c == 'S':
            map[y][x] = '.'
            start.append((y, x))
        if c == '@':
            map[y][x] = '.'
            end.add((y, x))

todo = deque()
todo.append(tuple(start))

while True:
    first = todo.popleft()
    if first == ():
        break
    tomove = first[0]
