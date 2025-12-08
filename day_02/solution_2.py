def is_valid(product_id):
    product_id_str = str(product_id)
    l = len(product_id_str)
    for i in range(1, l // 2 + 1):
        if product_id_str == product_id_str[:i] * (l // i):
            return False
    return True

with open("input.txt", "r") as input_file:
    ranges = input_file.readlines()[0].split(",")
    res = 0
    for r in ranges:
        start, end = map(int, r.split("-"))
        for product_id in range(start, end + 1):
            if not is_valid(product_id):
                res += product_id

    with open("output_2.txt", "w") as output_file:
        output_file.write(str(res))
