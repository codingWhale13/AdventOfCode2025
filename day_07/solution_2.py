from functools import lru_cache


@lru_cache
def count_timelines(level, pos):
    if level == h or pos < 0 or pos >= w:
        return 1  # Count this timeline once and terminate

    if grid[level][pos] == ".":
        return count_timelines(level + 1, pos)
    else:
        left = count_timelines(level + 1, pos - 1)
        right = count_timelines(level + 1, pos + 1)
        return left + right


with open("input.txt", "r") as input_file:
    start_pos = None
    grid = []
    for line in input_file.readlines():
        line = line.rstrip()
        if start_pos is None:
            start_pos = line.index("S")
            w = len(line)
        else:
            grid.append(line)
    h = len(grid)

    timelines = count_timelines(level=0, pos=start_pos)

    with open("output_2.txt", "w") as output_file:
        output_file.write(str(timelines))
