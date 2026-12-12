
from heapq import heappop, heappush
from sys import stdin

W = 1

def encode(y, x):
    return y*W + x

def decode(r):
    return (r//W, r%W)

def solve(map):
    # for line in map:
    #     print(line)
    start = []
    endarr = []
    end = set()
    for r, c in enumerate(map):
        (y, x) = decode(r)
        if c == '@':
            map[encode(y,x)] = '.'
            start.append((y, x))
        if c == 'S':
            map[encode(y,x)] = '.'
            endarr.append((y, x))
            end.add((y, x))

    around = [(-1, 0), (1, 0), (0, -1), (0, 1)]

    def dist(state, endarr):
        res = 0
        for i in range(len(state)):
            (sy, sx) = state[i]
            (ey, ex) = endarr[i]
            res += abs(sy-ey)+abs(sx-ex)
        return res

    todo = []
    visited = set()

    def to_queue(first, dy, dx, length):
        second = []
        for (oy, ox) in first:
            y = oy + dy
            x = ox + dx
            second.append((y, x) if map[encode(y,x)] == '.' else (oy, ox))
        second = tuple(second)
        if second in visited:
            return None
        visited.add(second)
        isend = True
        for (y, x) in second:
            if (y, x) not in end:
                isend = False
                break
        if isend:
            return length
        heappush(todo, ((len(second)*length+dist(second, endarr), (second, length))))
        return None

    to_queue(start, 0, 0, 0)

    while True:
        _, (first, length) = heappop(todo)
        if first == ():
            print(length)
            return length
        # print("pop", first, length)
        for dy, dx in around:
            q = to_queue(first, dy, dx, length+1)
            if q:
                print(q)
                return q

total = 1
map = []
for line in stdin:
    if line.strip() == "":
        total *= solve(map)
        map = []
        continue
    W = len(line.strip())
    map += list(line.strip())
total *= solve(map)
print(total)
