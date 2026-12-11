s = 'roygbv'
d = {c: i for i, c in enumerate(s)}
w = input()
w=reversed(sorted(w, key=lambda x:(5+d[x])%6))
print(w)
last = 'r'
res = 0
for c in w:
    add = ((d[c]-d[last]) + 6) % 6
    if add==0:
        add=6
    # print(add)
    res += add
    last = c
print(res)
