import os

TEMPLATE_1 = """with open("input.txt", "r") as input_file:
    for line in input_file.readlines():
        pass # TODO

    # TODO

    with open("output_1.txt", "w") as output_file:
        output_file.write("")  # TODO
"""

TEMPLATE_2 = """with open("input.txt", "r") as input_file:
    for line in input_file.readlines():
        pass # TODO

    # TODO

    with open("output_2.txt", "w") as output_file:
        output_file.write("")  # TODO
"""

for day in range(1, 15):
    day_folder = f"day_{day:02d}"
    os.makedirs(day_folder, exist_ok=True)
    with open(f"{day_folder}/input.txt", "w") as output_file:
        output_file.write("")
    with open(f"{day_folder}/solution_1.py", "w") as f:
        f.write(TEMPLATE_1)
    with open(f"{day_folder}/solution_2.py", "w") as f:
        f.write(TEMPLATE_2)
