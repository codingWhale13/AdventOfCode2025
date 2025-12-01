MOD = 100

with open("input.txt", "r") as input_file:
    pos = 50
    res = 0
    for line in input_file.readlines():
        direction = line[0]
        count = int(line[1:])
        if direction == "L":
            pos = (pos - count + count * MOD) % MOD  # Make sure we take mod of positive
        else:
            pos = (pos + count) % MOD
        if pos == 0:
            res += 1

    with open("output_1.txt", "w") as output_file:
        output_file.write(str(res))
