first = input()
N = len(first)
forest = [first]
for i in range(N-1):
    forest.append(input())
res = 0
for t in range(N):
    for b in range(t+1,N):
        w = b-t
        for l in range(N-w):
            r = l+w
            for rot in range(w):
                hash = True
                hash &= forest[t][l+rot] == '#'
                hash &= forest[b-rot][l] == '#'
                hash &= forest[t+rot][r] == '#'
                hash &= forest[b][r-rot] == '#'
                if hash:
                    res += 1


print(res)
