
from sys import stdin

acc = []
acc.append((2026, 2026))

commands = []

def countlen(acc):
    sum = 0
    for f, t in acc:
        sum += t-f+1
    return sum

def apply(line, f, t):
    if line[3] == '+':
        return (f - int(line[4]), t - int(line[4]))
    if line[3] == '-':
        return (int(line[2]) - t, int(line[2]) - f)
    assert False

def consolidate(acc):
    a = sorted(acc)
    newacc = [list(a[0])]
    for f, t in a:
        if newacc[-1][1] >= f-1:
            newacc[-1][1] = max(newacc[-1][1], t)
        else:
            newacc.append([f, t])
    last = -1e100
    for f, t in newacc:
        assert last < f-1
        last = t
    return [(f, t) for f, t in newacc]

for line in stdin:
    line = line.strip()
    line = line.split(' ')
    commands.append(line)
commands = reversed(commands)
for i, line in enumerate(commands):
    cond = True
    newacc = []
    if len(line) > 5:
        val = int(line[8])
        if line[7] == '>':
            for f, t in acc:
                (bf, bt) = apply(line, f, t)
                if bf > val:
                    newacc.append((bf, bt))
                    # for i, j in newacc:
                    #     assert(i <= j)
                elif bt > val:
                    newacc.append((val+1, bt))
                    # for i, j in newacc:
                    #     assert(i <= j)
                if not f > val:
                    newacc.append((f, min(t, val)))
                    # for i, j in newacc:
                    #     assert(i <= j)
        if line[7] == '<':
            for f, t in acc:
                (bf, bt) = apply(line, f, t)
                if bt < val:
                    newacc.append((bf, bt))
                    # for i, j in newacc:
                    #     assert(i <= j)
                elif bf < val:
                    newacc.append((bf, val-1))
                    # for i, j in newacc:
                    #     assert(i <= j)
                if not f < val:
                    newacc.append((max(f, val), t))
                    # for i, j in newacc:
                    #     assert(i <= j)
    else:
        for f, t in acc:
            newacc.append(apply(line, f, t))
    #         for i, j in newacc:
    #             assert(i <= j)
    #     for i, j in newacc:
    #         assert i <= j
    # for i, j in newacc:
    #     assert i <= j
    acc = consolidate(newacc)
    # print(i)
    print(i, len(acc), countlen(acc))

print(countlen(acc))
