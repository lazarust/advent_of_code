# /// script
# requires-python = ">=3.12"
# dependencies = []
# ///


def main() -> None:
    # with open("./inputs/day01.txt") as f:
    with open("./inputs/day01.txt") as f:
        data = f.read()

    dict_map = {}
    for num in data.strip().split("\n"):
        if not dict_map.get(num):
            dict_map[num] = 1
        else:
            dict_map[num] += 1

    print(sorted(dict_map.items(), key=lambda i: i[1], reverse=True)[:3])
    sum = 1
    for x, y in sorted(dict_map.items(), key=lambda i: i[1], reverse=True)[:3]:
        sum *= int(x)

    print(sum)


if __name__ == "__main__":
    main()
