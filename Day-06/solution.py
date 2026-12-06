from collections import defaultdict, deque

lines = open("./input.txt").readlines()
adj = defaultdict(list)
indeg = defaultdict(int)

for line in lines:
    node, rest = line.split("-")
    rest = list(map(int, rest.split(",")))
    node = int(node)

    for value in rest:
        adj[node].append(value)
        adj[value].append(node)
        indeg[value] += 1
        indeg[node] += 1

corners = set()
for val, freq in indeg.items():
    if (freq == 2):
        corners.add(val)

def bfs_diag(node : int):
    vis = set()
    queue = list()
    dist = 0
    queue.append(node)
    vis.add(node)
    while (len(queue)):
        length = len(queue)
        dist += 1
        cur_nodes = set(queue)

        if (len(cur_nodes.intersection(corners)) == 2):
            return cur_nodes, dist
        for _ in range(length):
            next_node = queue[0]
            queue.pop(0)

            for cand in adj[next_node]:
                if (cand not in vis):
                    vis.add(cand)
                    queue.append(cand)

print (corners)
random_corner = corners.pop()
print (f"Starting from {random_corner}")
diagonal, side_len = bfs_diag(random_corner)
corners.add(random_corner)

next_two = corners.intersection(diagonal)
random_corner_2 = next_two.pop()
print (f"Exploring from {random_corner_2}")

diagonal2, _ = bfs_diag(random_corner_2)

print (diagonal.intersection(diagonal2))
print (side_len)

# Part 2
P1, P2, P3 = (47, 30), (29, 59), (56, 35)
TARGET = 2026

def bfs_dist(start : int):
    dist = {start: 0}
    queue = deque([start])
    while (len(queue)):
        node = queue.popleft()
        for nxt in adj[node]:
            if (nxt not in dist):
                dist[nxt] = dist[node] + 1
                queue.append(nxt)
    return dist

n = side_len
A = random_corner                                  # A -> (0, 0)
dA = bfs_dist(A)
B = [c for c in corners if dA[c] == n - 1][0]      # B -> (n-1, 0)
dB = bfs_dist(B)

def pos(v : int):
    col = (dA[v] - dB[v] + n - 1) // 2
    row = (dA[v] + dB[v] - (n - 1)) // 2
    return col, row

c1, r1 = pos(1)
c2, r2 = pos(2)
c3, r3 = pos(3)
ct, rt = pos(TARGET)

def place(c, r, right, down):
    return (P1[0] + (c - c1) * right[0] + (r - r1) * down[0],
            P1[1] + (c - c1) * right[1] + (r - r1) * down[1])

found = False
for a in range(-50, 51):
    for b in range(-50, 51):
        right = (a, b)
        for down in [(-b, a), (b, -a)]:
            if (place(c2, r2, right, down) == P2 and place(c3, r3, right, down) == P3):
                print (f"right step: {right}, down step: {down}")
                print (f"Part 2: {place(ct, rt, right, down)}")
                found = True
if (not found):
    print ("No integer step found - widen the range")