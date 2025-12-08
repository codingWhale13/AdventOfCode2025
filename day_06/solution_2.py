with open("input.txt", "r") as input_file:
    lines = []
    for line in input_file.readlines():
        lines.append(line.rstrip("\n"))

    h, w = len(lines), len(lines[0])
    values = []
    res = 0
    for x in range(w):
        if all(lines[y][x] == " " for y in range(h)):
            # Calculate result of current problem
            res += eval(operand.join(map(str, values)))

            # Start new problem
            values = []
        else:
            value = int("".join(lines[y][x] for y in range(h - 1)).replace(" ", ""))
            values.append(value)
            if lines[-1][x] != " ":
                operand = lines[-1][x]

    # Calculate result of final problem
    res += eval(operand.join(map(str, values)))

    with open("output_2.txt", "w") as output_file:
        output_file.write(str(res))
