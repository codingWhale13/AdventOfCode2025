with open("input.txt", "r") as input_file:
    problems = None
    for line in input_file.readlines():
        line = line.rstrip()
        if line[0] in "+*":
            operands = line.split()
        else:
            values = [int(value) for value in line.split()]
            if problems is None:
                problems = [[value] for value in values]
            else:
                for i in range(len(problems)):
                    problems[i].append(values[i])

    res = 0
    for i in range(len(problems)):
        res += eval(operands[i].join(map(str, problems[i])))

    with open("output_1.txt", "w") as output_file:
        output_file.write(str(res))
