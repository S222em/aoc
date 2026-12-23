from collections import Counter
from os import path

COMMON_COUNT = 3


def get_ids():
    parent = path.abspath(path.dirname(__file__))

    with open(path.join(parent, "puzzle.txt")) as puzzle:
        lines = puzzle.readlines()

    return lines


def main():
    ids = get_ids()

    count = Counter(ids)

    uncommon = sorted(count.items(), key=lambda item: item[1])

    uncommon = uncommon[0:COMMON_COUNT]

    result = 1

    for id, count in uncommon:
        result *= int(id)

    print(result)


if __name__ == "__main__":
    main()
