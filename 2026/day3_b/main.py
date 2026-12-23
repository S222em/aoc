from copy import deepcopy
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

    # Look at every possible tree pair.
    for nx in range(x + 1, width):
        for ny in range(y, width):
            if grid[nx][ny] != TREE:
                continue

            # Based on the distance between the pairs, we can infer
            # where the other two corners of the square should be.
            dx = nx - x
            dy = ny - y

            if not is_tree(x - dy, y + dx, grid):
                continue

            if not is_tree(nx - dy, ny + dx, grid):
                continue

            squares += 1

    return squares


def is_tree(x: int, y: int, grid: list[list[str]]) -> bool:
    width = len(grid)

    if x < 0 or x >= width:
        return False

    if y < 0 or y >= width:
        return False

    return grid[x][y] == TREE


if __name__ == "__main__":
    main()
