program = open("input.txt", "r").read().strip()
standard_path = "roygbv"


def distance(a, b):
    if a == b:
        return len(standard_path)
    parts = standard_path.split(a)
    path_forward = parts[1] + parts[0]
    return path_forward.index(b) + 1


# p1
def sum_dist(program):
    position = "r"
    s = 0
    for destination in program:
        d = distance(position, destination)
        s += d
        position = destination
    return s


print(sum_dist(program))

# p2
counts = {}
for pos in program:
    if pos not in counts:
        counts[pos] = 0
    counts[pos] += 1

position = "r"
path = ""

while True:
    if not counts:
        break

    next_dest = ""
    next_dist = 0
    for dest in standard_path:
        if dest not in counts:
            continue
        d = distance(position, dest)
        if d > next_dist:
            next_dest = dest
            next_dist = d
    path += next_dest * counts[next_dest]
    del counts[next_dest]

print(sum_dist(path))
