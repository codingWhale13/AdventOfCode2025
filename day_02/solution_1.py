def is_valid(product_id):
    product_id_str = str(product_id)
    return product_id_str != product_id_str[:len(product_id_str) // 2] * 2

with open("input.txt", "r") as input_file:
    ranges = input_file.readlines()[0].split(",")
    res = 0
    for r in ranges:
        start, end = map(int, r.split("-"))
        for product_id in range(start, end + 1):
            if not is_valid(product_id):
                res += product_id

    with open("output_1.txt", "w") as output_file:
        output_file.write(str(res))
