with open("input.txt", "r") as input_file:
    mode = 0  # Data mode (0) vs. query mode (1)
    ranges = []
    queries = []
    for line in input_file.readlines():
        line = line.rstrip()
        if line == "":
            mode = 1
        elif mode == 0:
            ranges.append(tuple(map(int, line.split("-"))))

    ranges.sort()

    res = 0
    is_fresh_until = -1
    for start, end in ranges:
        if start <= is_fresh_until:
            if end > is_fresh_until:
                res += end - is_fresh_until
                is_fresh_until = end
        else:
            res += end - start + 1
            is_fresh_until = end

    with open("output_2.txt", "w") as output_file:
        output_file.write(str(res))
