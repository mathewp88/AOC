"""
Advent of Code 2025 - Day 4
"""


def part1(input_str: str) -> int:
    """Solve part 1"""
    lines = input_str.strip().splitlines()
    full_arr = [list(x) for x in lines]
    rows = len(full_arr)
    cols = len(full_arr[0])
    dirs = [(0, 1), (0, -1), (1, 0), (-1, 0), (1, 1), (1, -1), (-1, 1), (-1, -1)]
    rolls = 0
    for i in range(rows):
        for j in range(cols):
            if full_arr[i][j] != "@":
                continue
            count = 0
            for dx, dy in dirs:
                ni = i + dx
                nj = j + dy
                if 0 <= ni < rows and 0 <= nj < cols:
                    if full_arr[ni][nj] == "@":
                        count += 1
            if count < 4:
                rolls += 1
    return rolls


def part2(input_str: str) -> int:
    """Solve part 2"""
    lines = input_str.strip().splitlines()
    full_arr = [list(x) for x in lines]
    rows = len(full_arr)
    cols = len(full_arr[0])
    dirs = [(0, 1), (0, -1), (1, 0), (-1, 0), (1, 1), (1, -1), (-1, 1), (-1, -1)]
    rolls = 0
    removed = True
    while removed:
        removed = False
        for i in range(rows):
            for j in range(cols):
                if full_arr[i][j] != "@":
                    continue
                count = 0
                for dx, dy in dirs:
                    ni = i + dx
                    nj = j + dy
                    if 0 <= ni < rows and 0 <= nj < cols:
                        if full_arr[ni][nj] == "@":
                            count += 1
                if count < 4:
                    rolls += 1
                    removed = True
                    full_arr[i][j] = "."
    return rolls


if __name__ == "__main__":
    from aoc_helper import run

    run(2025, 4, part1, part2)
