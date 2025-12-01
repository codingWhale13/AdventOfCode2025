MOD = 100

with open("input.txt", "r") as input_file:
    pos = 50
    res = 0
    for line in input_file.readlines():
        direction = line[0]
        count = int(line[1:])
        if direction == "L":
            steps_until_first_0 = MOD if pos == 0 else pos
            pos = (pos - count + count * MOD) % MOD  # Make sure we take mod of positive
        else:
            steps_until_first_0 = MOD - pos
            pos = (pos + count) % MOD
        res += int(count >= steps_until_first_0) + max(count - steps_until_first_0, 0) // MOD

    with open("output_2.txt", "w") as output_file:
        output_file.write(str(res))
