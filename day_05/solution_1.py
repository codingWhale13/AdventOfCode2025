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
        elif mode == 1:
            queries.append(int(line))

    res = 0
    for q in queries:
        for start, end in ranges:
            if start < q <= end:
                res += 1
                break

    with open("output_1.txt", "w") as output_file:
        output_file.write(str(res))
