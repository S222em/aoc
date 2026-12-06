from collections import Counter
from itertools import repeat
from os import path

WAYPOINTS_PATERN = "roygbv"


def get_program() -> str:
    parent = path.abspath(path.dirname(__file__))

    with open(path.join(parent, "puzzle.txt")) as puzzle:
        program = puzzle.readlines()[0].strip()

    return program


def build_distance_map() -> dict[tuple[str, str], int]:
    map = {}
    waypoints = list(WAYPOINTS_PATERN)
    waypoint_count = len(WAYPOINTS_PATERN)
    indexes = {waypoint: index for index, waypoint in enumerate(waypoints)}

    for a in WAYPOINTS_PATERN:
        a_index = indexes[a]
        for b in WAYPOINTS_PATERN:
            b_index = indexes[b]

            distance = (b_index - a_index) % waypoint_count

            map[(a, b)] = distance if distance > 0 else waypoint_count

    return map


def repeat_instruction(instruction: str, times: int) -> str:
    return str.join("", repeat(instruction, times))


def main():
    program = get_program()

    distance_map = build_distance_map()

    instructions = Counter(program)

    position = WAYPOINTS_PATERN[0]
    total_distance = distance_map[(position, position)] * (instructions[position])
    instructions.pop(position)

    while instructions:
        distances = [
            (instruction, distance_map[(position, instruction)])
            for instruction in instructions
        ]

        position, distance = max(distances, key=lambda item: item[1])

        total_distance += distance + (
            distance_map[(position, position)] * (instructions[position] - 1)
        )

        instructions.pop(position)

    print(total_distance)


if __name__ == "__main__":
    main()
