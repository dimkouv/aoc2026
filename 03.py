def build_grid():
    grid = {}
    width = 0
    height = 0

    with open("input.txt", "r") as f:
        for i, line in enumerate(f.readlines()):
            width = len(line) - 1
            height = i + 1
            for j, c in enumerate(line):
                if c == "#":
                    grid[(i, j)] = True
    return grid, (height, width)


def count_boxes(grid, dim):
    cnt = 0
    for point in grid:
        for i in range(point[0] + 1, dim[0]):
            p2 = (i, point[1])
            if p2 in grid:
                dist = i - point[0]
                p3 = (i, point[1] + dist)
                if p3 in grid:
                    p4 = (point[0], point[1] + dist)
                    if p4 in grid:
                        cnt += 1

    return cnt


def part2(grid, dim):
    cnt = 0
    for t in grid:
        for r in grid:
            dy = r[0] - t[0]
            dx = r[1] - t[1]
            if dy <= 0 or dx <= 0:
                continue
            l = (t[0] + dx, t[1] - dy)
            b = (r[0] + dx, r[1] - dy)
            if l in grid and b in grid:
                cnt += 1
    return cnt


def dist(p1, p2):
    dx = abs(p1[1] - p2[1])
    dy = abs(p1[0] - p2[0])
    return (dx + dy) / 2


grid, dim = build_grid()
cnt = count_boxes(grid, dim)
print(cnt)

print(count_boxes(grid,dim) + part2(grid, dim))
