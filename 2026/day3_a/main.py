from os import path

TREE = "#"


def get_grid():
    parent = path.abspath(path.dirname(__file__))

    with open(path.join(parent, "puzzle.txt")) as puzzle:
        lines = puzzle.readlines()

    grid = [list(line.strip()) for line in lines]

    return grid


def main():
    grid = get_grid()

    squares = count_squares(grid)

    print(squares)


def count_squares(grid: list[list[str]]) -> int:
    squares = 0

    for x in range(len(grid)):
        for y in range(len(grid)):
            squares += count_squares_from(x, y, grid)

    return squares


def count_squares_from(x: int, y: int, grid: list[list[str]]) -> int:
    if grid[x][y] != TREE:
        return 0

    width = len(grid)

    squares = 0

    # Only navigate navigate to the bottom right.
    # This way we only look for squares from the top left tree.
    # Prevents finding duplicates.
    for d in range(1, width - max(x, y)):
        if grid[x + d][y + d] != TREE:
            continue

        if grid[x + d][y] != TREE:
            continue

        if grid[x][y + d] != TREE:
            continue

        squares += 1

    return squares


if __name__ == "__main__":
    main()
