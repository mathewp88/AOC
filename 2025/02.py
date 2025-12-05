"""
Advent of Code 2025 - Day 2
"""

import re


def part1(input_str: str) -> int:
    """Solve part 1"""
    lines = input_str.strip().split(",")
    invalid = 0
    for i in lines:
        start, end = i.split("-")
        for j in range(int(start), int(end) + 1):
            js = str(j)
            if js[0 : len(js) // 2] == js[len(js) // 2 :]:
                invalid += j
    return invalid


def part2(input_str: str) -> int:
    """Solve part 2"""
    lines = input_str.strip().split(",")
    invalid = 0
    for i in lines:
        start, end = i.split("-")
        for j in range(int(start), int(end) + 1):
            js = str(j)
            if re.match(r"^(.+?)\1+$", js):
                invalid += j
    return invalid


if __name__ == "__main__":
    from aoc_helper import run

    run(2025, 2, part1, part2)
