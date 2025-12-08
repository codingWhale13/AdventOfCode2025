def get_max_joltage(values, n=12):
    # Default: use last n values
    # Improve if possible
    l = len(values)
    used = [False for _ in range(l)]
    for i in range(n):
        pos = l - n + i  # Start here
        best_value = values[pos]
        used[pos] = True
        last_pos = pos

        while pos > 0:  # Iterate from right to left
            pos -= 1
            if used[pos]:
                break  # Can't go any further to the left
            if values[pos] >= best_value:
                best_value = values[pos]
                used[last_pos] = False
                used[pos] = True
                last_pos = pos

    res = ""
    for i in range(l):
        if used[i]:
            res += str(values[i])

    return int(res)

with open("input.txt", "r") as input_file:
    res = 0
    for line in input_file.readlines():
        res += get_max_joltage([int(c) for c in line.rstrip()])

    with open("output_2.txt", "w") as output_file:
        output_file.write(str(res))
