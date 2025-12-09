from math import sqrt


def get_dist(p1, p2):
    res = 0
    for i in range(3):
        res += (p1[i] - p2[i]) ** 2

    return sqrt(res)


with open("input.txt", "r") as input_file:
    points = []
    for line in input_file.readlines():
        points.append([int(i) for i in line.split(",")])
    n = len(points)
    graph = [set() for _ in range(n)]

    # Calculate all pairwise distances as tuples (dist, idx of point 1, idx of point 2)
    dists = []
    for i in range(n):
        for j in range(i + 1, n):
            dist = get_dist(points[i], points[j])
            dists.append((dist, i, j))

    # Merge closest pairs until everything's connected
    dists.sort()
    dists_idx = 0
    while True:
        dist, idx_a, idx_b = dists[dists_idx]
        dists_idx += 1

        graph[idx_a].add(idx_b)
        graph[idx_b].add(idx_a)

        # Calculate circuits
        circuits = []
        used = [False for _ in range(n)]
        for start in range(n):
            if used[start]:
                continue

            circuit_members = []
            frontier = [start]
            while len(frontier) > 0:
                new_frontier = []
                for idx in frontier:
                    if used[idx]:
                        continue
                    circuit_members.append(idx)
                    used[idx] = True
                    for neighbor in graph[idx]:
                        new_frontier.append(neighbor)
                frontier = new_frontier
            circuits.append(circuit_members)

        # When done, store as result the multiplied x coordinates of the two points we just merged
        if len(circuits) == 1:
            res = points[idx_a][0] * points[idx_b][0]
            break

    with open("output_2.txt", "w") as output_file:
        output_file.write(str(res))
