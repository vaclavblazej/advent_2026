# A is at 10606,13707
# B is +17,-161 from A
# C is -91,+60 from D
# E is at 10379,13888
# G is +0,-0 from H
# SHOVEL is between F and C
# F is at 9960,13817
# D is between E and B

from collections import defaultdict
from sys import stdin

processed = set()
dp = {}
resolved = defaultdict(int)

class Unknown:
    def __init__(self, me):
        self.me = me
    def eval(self):
        assert False
    def ready(self):
        return False

class Exact:
    def __init__(self, me, x, y):
        self.me = me
        self.x = x
        self.y = y
    def eval(self):
        dp[self.me] = (self.x, self.y)
        resolved[self.me] = 1
    def ready(self):
        return True

class Between:
    def __init__(self, me, a, b):
        self.me = me
        self.a = a
        self.b = b
    def eval(self):
        if resolved[self.me] == 0:
            (ax, ay) = dp[self.a]
            (bx, by) = dp[self.b]
            dp[self.me] = ((ax+bx)//2, (ay+by)//2)
            resolved[self.me] = 1
            return
        n = self.a if resolved[self.a] == 0 else self.b
        o = self.b if resolved[self.a] == 0 else self.a
        (x, y) = dp[self.me]
        (ox, oy) = dp[o]
        dp[n] = (2*x - ox, 2*y - oy)
        resolved[n] = 1
    def ready(self):
        return resolved[self.a] + resolved[self.b] + resolved[self.me] >= 2

class NextTo:
    def __init__(self, me, a, dx, dy):
        self.me = me
        self.a = a
        self.dx = dx
        self.dy = dy
    def eval(self):
        if resolved[self.me] == 0:
            (ax, ay) = dp[self.a]
            dp[self.me] = (ax+self.dx, ay+self.dy)
            resolved[self.me] = 1
        else:
            (ax, ay) = dp[self.me]
            dp[self.a] = (ax-self.dx, ay-self.dy)
            resolved[self.a] = 1
    def ready(self):
        return resolved[self.a] + resolved[self.me] >= 1

pts = []

for line in stdin:
    words = line.strip().split(' ')
    name = words[0]
    # print('pts +=', name)
    if 'at' == words[2]:
        x, y = words[3].split(',')
        pts.append(Exact(name, int(x), int(y)))
    elif 'between' == words[2]:
        pts.append(Between(name, words[3], words[5]))
    elif 'from' == words[3]:
        dx, dy = words[2].split(',')
        pts.append(NextTo(name, words[4], int(dx), int(dy)))
    else:
        assert False


ppts = []
# for k, p in pts.items():
#     ppts.append((k, p))
# for k, p in ppts:
#     if k not in processed and p.ready():
#         print(k)
#         p.eval()
#         processed.add(k)
for i in range(200):
    for j, p in enumerate(pts):
        if j not in processed and p.ready():
            p.eval()
            processed.add(j)

print(len(dp))
x, y = dp["X"]
print(f"{x},{y}")
