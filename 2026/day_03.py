# /// script
# requires-python = ">=3.14"
# dependencies = []
# ///

import sys


def main() -> None:
    if len(sys.argv) >= 2 and sys.argv[1] == "test":
        file = "./inputs/test_day03.txt"
    else:
        file = "./inputs/day03.txt"
    with open(file) as f:
        data = f.read()

    print(data)

    trees_per_col = {}
    i = 0
    for row in data.strip().split("\n"):
        test = []
        j = 0
        for char in row:
            test.append(char)
            if char == "#":
                if j in trees_per_col.keys():
                    trees_per_col[j].append(i)
                else:
                    trees_per_col[j] = [i]
            j += 1
        i += 1

    count = 0
    for col_num in sorted(trees_per_col):
        rows = trees_per_col[col_num]
        for i, row_num in enumerate(rows):
            for second_row_num in rows[i + 1 :]:
                if len(rows) > i + 1:
                    dist = second_row_num - row_num
                    matched_col = col_num + dist
                    if (
                        matched_col in trees_per_col
                        and row_num in trees_per_col[matched_col]
                        and row_num + dist in trees_per_col[matched_col]
                    ):
                        count += 1

    print(f"Part 1: {count}")


if __name__ == "__main__":
    main()
