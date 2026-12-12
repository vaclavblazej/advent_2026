from collections import defaultdict
from sys import stdin

scheduled = []

class Variable:
    def __init__(self, me):
        self.me = me
        self.value = None
        self.contained_in = []

    def set(self, newval):
        self.value = newval
        for c in self.contained_in:
            c.decrease()

class Connector:
    def __init__(self, vars, func):
        self.vars = vars
        self.func = func
        self.remains = len(vars)
        for var in vars:
            var.contained_in.append(self)
            if var.value is not None:
                self.decrease()

    def decrease(self):
        self.remains -= 1
        if self.remains == 1:
            scheduled.append(self)

    def evaluate(self):
        self.func(vars)

vars = {}
connectors = []

def get_var(name):
    if name not in vars:
        vars[name] = Variable(name)
    return vars[name]

def get_dist_var(f, t):
    [f, t] = sorted([f, t])
    name = f'dist_{f}_{t}'
    if name not in vars:
        vars[name] = Variable(name)
    return vars[name]

for line in stdin:
    words = line.strip().split(' ')
    name = words[0]
    # print('pts +=', name)
    if 'at' == words[2]:
        x, y = words[3].split(',')
        get_var(name).set((int(x), int(y)))
    elif 'between' == words[2]:
        get_dist_var()
        Connector(get_var(name), get_var(words[3]))
        # name
        # words[3]
        # words[5]
    elif 'from' == words[3]:
        dx, dy = words[2].split(',')
        pt = (int(dx), int(dy))
        pts.append(NextTo(name, words[4], pt))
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
