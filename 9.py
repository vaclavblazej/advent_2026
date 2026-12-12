from sys import stdin

map = []
for line in stdin:
    map.append(line.strip())

H = len(map)
W = len(map[0])
print("size:", H, W)
a = [[0]*(2*W+1) for _ in range(2*H+1)]
for yy, line in enumerate(map):
    y = yy*2+1
    for xx, c in enumerate(line):
        x = xx*2+1
        if c == '#':
            a[y][x+1] = -1
            a[y][x-1] = -1
            a[y+1][x] = -1
            a[y-1][x] = -1
        if c == '|':
            a[y][x+1] = -1
            a[y][x-1] = -1
            a[y+1][x] = 1
            a[y-1][x] = 1
        if c == '-':
            a[y][x+1] = 1
            a[y][x-1] = 1
            a[y+1][x] = -1
            a[y-1][x] = -1
        if c == 'L':
            a[y][x+1] = 1
            a[y][x-1] = -1
            a[y+1][x] = -1
            a[y-1][x] = 1
        if c == 'F':
            a[y][x+1] = 1
            a[y][x-1] = -1
            a[y+1][x] = 1
            a[y-1][x] = -1
        if c == '7':
            a[y][x+1] = -1
            a[y][x-1] = 1
            a[y+1][x] = 1
            a[y-1][x] = -1
        if c == 'J':
            a[y][x+1] = -1
            a[y][x-1] = 1
            a[y+1][x] = -1
            a[y-1][x] = 1

around = [(-1, 0), (0, 1), (1, 0), (0, -1)]

shape_map = {
    (-1, -1, -1, -1): '#',
    (1, -1, 1, -1): '|',
    (-1, 1, -1, 1): '-',
    (1, 1, -1, -1): 'L',
    (-1, 1, 1, -1): 'F',
    (-1, -1, 1, 1): '7',
    (1, -1, -1, 1): 'J',
}

time_map = {
    '|': 2,
    '-': 3,
    'F': 5,
    '7': 7,
    'L': 11,
    'J': 13,
}

def other_end(yy, xx, dy, dx):
    oy = 2*yy + 1
    ox = 2*xx + 1
    y = oy+2*dy
    x = ox+2*dx
    dy = -dy
    dx = -dx
    while True:
        if get_shape(y//2,x//2) == '.':
            break
        for (ddy, ddx) in around:
            if a[y+ddy][x+ddx] == 1 and (ddy!=dy or ddx!=dx):
                dy=-ddy
                dx=-ddx
                y += 2*ddy
                x += 2*ddx
                # print(y, x)
                break
    return (y, x)

def get_shape(yy, xx):
    oy = 2*yy+1
    ox = 2*xx+1
    w = []
    for dy, dx in around:
        x = ox + dx
        y = oy + dy
        w.append(a[y][x])
    if tuple(w) in shape_map:
        return shape_map[tuple(w)]
    return '.'

for xx in range(W):
    x = 2*xx+1
    a[0][x] = -1
    a[2*H][x] = -1
for yy in range(H):
    y = 2*yy+1
    a[y][0] = -1
    a[y][2*W] = -1

def ppp(arr):
    for y in range(H):
        for x in range(W):
            print(get_shape(y, x), end='')
        print()

def time(yy, xx):
    shape = get_shape(yy, xx)
    if shape in time_map:
        return time_map[shape]
    return 0

def total_cost(arr):
    total = 0
    for y in range(H):
        for x in range(W):
            t = time(y, x)           
            total += t*(1 + y + 1000*x)
    return total

def find_and_plumb():
    change = False
    for yy in range(H):
        for xx in range(W):
            if get_shape(yy, xx) == '.':
                for dy, dx in around:
                    oy = 2*yy+1
                    ox = 2*xx+1
                    y = oy+dy
                    x = ox+dx
                    if a[y][x] == 1:
                        oey, oex = other_end(yy, xx, dy, dx)
                        print('searched', oy, ox, dy, dx, ' found', oey, oex)
                        if abs(oey-oy) + abs(oex-ox) <= 2:
                            midy = (oey+oy)//2
                            midx = (oex+ox)//2
                            if a[midy][midx] == 0:
                                a[midy][midx] = -1
                                print('plumbed', oey, oex, oy, ox, midy, midx)
                                change = True
    return change

while True:
    print()
    change = False
    for yy in range(H):
        oy = yy*2+1
        for xx in range(W):
            ox = xx*2+1
            plus = 0
            minus = 0
            for dx, dy in around:
                x = ox + dx
                y = oy + dy
                if a[y][x] == 1:
                    plus += 1
                if a[y][x] == -1:
                    minus += 1
            if plus == 2 and minus == 2:
                continue
            if plus == 2:
                for dx, dy in around:
                    x = ox + dx
                    y = oy + dy
                    if a[y][x] != 1:
                        a[y][x] = -1
                        change = True
            if minus == 2:
                for dx, dy in around:
                    x = ox + dx
                    y = oy + dy
                    if a[y][x] != -1:
                        a[y][x] = 1
                        change = True
    if not change and not find_and_plumb():
        break

ppp(a)

# yy = 3
# xx = 4
# print("check", yy*2+1, xx*2+1, other_end(yy, xx, 0, -1))
#
#
print(total_cost(a))
