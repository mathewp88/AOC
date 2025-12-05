"""
Advent of Code 2025 - Day 1
"""


def part1(input_str: str) -> int:
    """Solve part 1"""
    lines = input_str.strip().splitlines()
    pos = 50
    val = 0
    for line in lines:
        pos += (1 if line[0] == "R" else -1) * int(line[1:])
        val += pos % 100 == 0
    return val


def part2(input_str: str) -> int:
    """Solve part 2"""
    lines = input_str.strip().splitlines()
    pos = 50
    val = 0
    for line in lines:
        dist = int(line[1:])
        dist_from_zero = ((-1 if line[0] == "R" else 1) * pos) % 100
        if dist >= dist_from_zero:
            val += pos != 0
            val += (dist - dist_from_zero) // 100
        pos = (pos + (1 if line[0] == "R" else -1) * dist) % 100

    return val


if __name__ == "__main__":
    from aoc_helper import run

    run(2025, 1, part1, part2)
