# /// script
# requires-python = ">=3.12"
# dependencies = []
# ///

import sys


def main() -> None:
    if len(sys.argv) >= 2 and sys.argv[1] == "test":
        file = "./inputs/test_day01.txt"
    else:
        file = "./inputs/day01.txt"
    with open(file) as f:
        data = f.read()

    split_data = data.strip().split("\n")
    int_data = [int(d) for d in split_data]
    dict_map = {}
    for num in int_data:
        if not dict_map.get(num):
            dict_map[num] = 1
        else:
            dict_map[num] += 1

    sum = 1
    for x, y in sorted(dict_map.items(), key=lambda i: i[1], reverse=True)[:3]:
        sum *= int(x)

    print(f"Part 1: {sum}")

    sum = 1
    for x, y in sorted(dict_map.items(), key=lambda i: i[1], reverse=False)[:3]:
        sum *= int(x)

    print(f"Part 2: {sum}")


if __name__ == "__main__":
    main()
