# /// script
# requires-python = ">=3.14"
# dependencies = []
# ///


def process_input(inp: str) -> int:
    curr = 0
    path = "roygbv"
    traveled = 0
    for char in inp:
        if path[curr] == char:
            traveled += 6
        else:
            found = path.find(char)
            if found != -1:
                if found < curr:
                    traveled += len(path) - curr + found
                else:
                    traveled += found - curr
            curr = found
    return traveled


def main() -> None:
    inp = input("Instructions: ")
    print(f"Part 1: {process_input(inp)}")

    new_inp = ""
    for char in "rvbgyo":
        new_inp += char * inp.count(char)

    print(f"Part 2: {process_input(new_inp)}")


if __name__ == "__main__":
    main()
