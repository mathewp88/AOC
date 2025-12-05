"""
Advent of Code 2025 - Day 3
"""

def part1(input_str: str) -> int:
    """Solve part 1"""
    lines = input_str.strip().splitlines()
    sum = 0
    for line in lines:
        digs = [int(c) for c in line]
        first = max(digs[:-1])
        second = max(digs[digs.index(first) + 1 :])
        sum += 10 * first + second
    return sum


def part2(input_str: str) -> int:
    """Solve part 2"""
    lines = input_str.strip().splitlines()
    sum = 0
    for line in lines:
        digs = [int(c) for c in line]
        sum += get_max(digs, 11, 0)
    return sum


def get_max(input: list[int], upper: int, num: int) -> int:
    dig = max(input[:len(input)-upper])
    input = input[input.index(dig) + 1 :]
    num = 10 * num + dig
    upper -= 1
    if upper >= 0:
        return get_max(input, upper, num)
    else:
        return num


if __name__ == "__main__":
    from aoc_helper import run
    run(2025, 3, part1, part2)
