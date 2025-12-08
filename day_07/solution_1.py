with open("input.txt", "r") as input_file:
    beams = None
    splits = 0
    for line in input_file.readlines():
        if beams is None:
            beams = [line.index("S")]
            w = len(line.rstrip())
        else:
            beams_new = []
            for pos in beams:
                if line[pos] == ".":
                    beams_new.append(pos)
                else:
                    splits += 1
                    if pos > 0:
                        beams_new.append(pos - 1)
                    if pos < w - 1:
                        beams_new.append(pos + 1)
            beams = set(beams_new)

    with open("output_1.txt", "w") as output_file:
        output_file.write(str(splits))
