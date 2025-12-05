"""
Advent of Code 2025 - Day 5
"""


def part1(input_str: str) -> int:
    """Solve part 1"""
    lines = input_str.strip().split("\n\n")
    ranges = [tuple(map(int, r.split("-"))) for r in lines[0].splitlines()]
    ids = list(map(int, lines[1].splitlines()))
    fresh = 0
    for id in ids:
        if any(a <= id <= b for a, b in ranges):
            fresh += 1
    return fresh


def part2(input_str: str) -> int:
    """Solve part 2"""
    lines = input_str.strip().split("\n\n")
    ranges = [tuple(map(int, r.split("-"))) for r in lines[0].splitlines()]
    ranges.sort(key=lambda x: x[0])
    id_range = []
    id_range.append(ranges[0])
    for x, y in ranges:
        merge = True
        for k in range(len(id_range)):
            i, j = id_range[k]
            if not (y < i or x > j):
                id_range[k] = (min(i, x), max(j, y))
                merge = False
        if merge:
            id_range.append((x, y))
    total = sum([y - x + 1 for x, y in id_range])
    return total


if __name__ == "__main__":
    from aoc_helper import run

    run(2025, 5, part1, part2)
