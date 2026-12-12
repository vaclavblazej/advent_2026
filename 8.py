# Seed: abcde
# Password start: 60
# Password length: 8

from sys import stdin

lines = []
for line in stdin:
    lines.append(line.split(' '))

seed = lines[0][1].strip()
start = int(lines[1][2]) + 100000000000000
length = int(lines[2][2])
orig_len = len(seed)

i = 0
# while len(seed) < 2*1400+9:
while len(seed) < 2*14142136+9:
    seed += seed[i:i+i+1][::-1]
    i += 1
    print(len(seed))

i = 0
l = orig_len
while l+i+1 < start:
    l += i+1
    i += 1

print(i, i+length, len(seed), i+i+1<len(seed))
print(seed[start-1:start+length-1])
print(seed[i:i+i+1][::-1][start-l-1:start-l-1+length])
