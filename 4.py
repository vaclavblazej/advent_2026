total = 0
s = ""
try:
    while True:
        s += input()
except:
    pass

N = len(s)
# print(s)
for i in range(1,N):
    ok = True
    ss = list(s)
    for w, j in enumerate(range(i,N)):
        if ss[j] == '?':
            ss[j] = ss[w]
        if ss[w] == '?':
            ss[w] = ss[j]
        ok &= ss[j] == ss[w]
    if ok:
        # print(ss)
        print(i)
        total += i
        break
else:
    print(N)
    total += N
print(total)
