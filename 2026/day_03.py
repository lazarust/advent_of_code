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

    trees = []
    for col_num in trees_per_col:
        for row_num in trees_per_col[col_num]:
            trees.append((row_num, col_num))
    trees.sort()

    count = 0
    for i, (row_num, col_num) in enumerate(trees):
        for second_row_num, second_col_num in trees[i + 1 :]:
            if second_col_num > col_num:
                row_dist = second_row_num - row_num
                col_dist = second_col_num - col_num
                third_col = col_num - row_dist
                fourth_col = second_col_num - row_dist
                if (
                    third_col in trees_per_col
                    and fourth_col in trees_per_col
                    and row_num + col_dist in trees_per_col[third_col]
                    and second_row_num + col_dist in trees_per_col[fourth_col]
                ):
                    count += 1

    print(f"Part 2: {count}")


if __name__ == "__main__":
    main()
