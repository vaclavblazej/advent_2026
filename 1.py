a = []
try:
    while True:
        w = int(input())
        a.append(w)
except:
    pass

d = {}
for e in a:
    print(e)
    d[e] = d.get(e, 0) + 1
s = sorted([(c,k) for k, c in d.items()])
print(s)
