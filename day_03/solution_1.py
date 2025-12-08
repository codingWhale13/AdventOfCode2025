def get_max_joltage(values):
    res = 0
    l = len(values)
    for a in range(l):
        for b in range(a + 1, l):
            res = max(res, values[a] * 10 + values[b])
    return res

with open("input.txt", "r") as input_file:
    res = 0
    for line in input_file.readlines():
        res += get_max_joltage([int(c) for c in line.rstrip()])

    with open("output_1.txt", "w") as output_file:
        output_file.write(str(res))
