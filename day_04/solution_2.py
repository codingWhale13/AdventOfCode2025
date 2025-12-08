def get_neighbors(x, y, h, w):
    for xd in range(-1, 2):
        for yd in range(-1, 2):
            if xd == yd == 0:
                continue
            nx, ny = x + xd, y + yd
            if -1 < nx < w and -1 < ny < h:
                yield nx, ny


with open("input.txt", "r") as input_file:
    grid = []
    for line in input_file.readlines():
        grid.append([c for c in line.rstrip()])
    h, w = len(grid), len(grid[0])

    res = 0
    progress = True
    while progress:
        progress = False
        for y in range(h):
            for x in range(w):
                if grid[y][x] != "@":
                    continue
                c = 0
                for nx, ny in get_neighbors(x, y, h, w):
                    if grid[ny][nx] == "@":
                        c += 1
                if c < 4:
                    res += 1
                    grid[y][x] = "."
                    progress = True

    with open("output_2.txt", "w") as output_file:
        output_file.write(str(res))
