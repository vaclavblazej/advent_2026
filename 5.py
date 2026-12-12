
def dig(res, val):
    if res == 0:
        return val
    return 10*res+val

def times(res, val):
    return res * val

def div(res, val):
    return res // val

def arrow(res, a, b):
    s = list(str(res))
    r = []
    for c in s:
        r.append(c if c != a else b)
    return int(''.join(r))

def oct(res):
    return int(f"{res:o}")
    # r = 0
    # i = 1
    # while res>0:
    #     r = r+(res%8)*i
    #     res //= 8
    #     i *= 10
    # return r

def bksp(res):
    return res//10

def parse(res, command):
    if command=='bksp':
        return bksp(res)
    if command=='oct':
        return oct(res)
    if '->' in command:
        return arrow(res, command[0], command[3])
    if '/' in command:
        return div(res, int(command[1:]))
    if '*' in command:
        return times(res, int(command[1:]))
    return dig(res, int(command))

opss = input().split(' ')
ops = []
res = 0
for os in opss:
    ops.append(os[1:-1])

a = set()
a.add(0)
mx = 0
while mx < len(a):
    mx = len(a)
    w = []
    for s in a:
        for o in ops:
            next = parse(s, o)
            # print(s, o, next)
            if next<10000:
                w.append(next)
    for q in w:
        a.add(q)
# print(a)
print(sum(a))
# print(o, res)
