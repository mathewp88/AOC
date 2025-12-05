#!/usr/bin/env python3
"""
Advent of Code CLI Framework

Usage:
    aoc.py -a <year> <day>           # Add new day template
    aoc.py <year> <day>              # Run both parts
    aoc.py -t <year> <day>           # Test with examples
    aoc.py -t <year> <day> -p <1|2>  # Test specific part
    aoc.py -s <year> <day> -p <1|2>  # Submit answer

Examples:
    aoc.py -a 2025 01                # Create 2025/01.py
    aoc.py 2025 01                   # Run both parts
    aoc.py -t 2025 01                # Test all examples
    aoc.py -t 2025 01 -p 1           # Test part 1 only
    aoc.py -s 2025 01 -p 2           # Submit part 2
"""

import argparse
import sys
from pathlib import Path
import subprocess

TEMPLATE = '''"""
Advent of Code {year} - Day {day}
"""

def part1(input_str: str) -> int:
    """Solve part 1"""
    lines = input_str.strip().splitlines()
    return 0


def part2(input_str: str) -> int:
    """Solve part 2"""
    lines = input_str.strip().splitlines()
    return 0


if __name__ == "__main__":
    from aoc_helper import run
    run({year}, {day}, part1, part2)
'''


def create_day(year: int, day: int):
    """Create a new day template"""
    year_dir = Path(str(year))
    year_dir.mkdir(exist_ok=True)

    day_file = year_dir / f"{day:02d}.py"

    if day_file.exists():
        print(f"✗ {day_file} already exists!")
        return False

    day_file.write_text(TEMPLATE.format(year=year, day=day))
    print(f"✓ Created {day_file}")
    return True


def run_day(
    year: int, day: int, test: bool = False, part: int = None, submit: bool = False
):
    """Run a specific day's solution"""
    day_file = Path(str(year)) / f"{day:02d}.py"

    if not day_file.exists():
        print(f"✗ {day_file} does not exist!")
        print(f"   Create it with: aoc.py -a {year} {day}")
        return False

    # Build command
    cmd = [sys.executable, "-m", f"{year}.{day:02d}"]

    if test:
        cmd.append("-t")
    if part:
        cmd.extend(["-p", str(part)])
    if submit:
        cmd.append("-s")

    # Run the solution
    result = subprocess.run(cmd)
    return result.returncode == 0


def main():
    parser = argparse.ArgumentParser(
        description="Advent of Code CLI",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__,
    )

    parser.add_argument("year", nargs="?", type=int, help="Year (e.g., 2025)")
    parser.add_argument("day", nargs="?", type=int, help="Day (e.g., 1)")

    parser.add_argument(
        "-a", "--add", action="store_true", help="Create new day template"
    )
    parser.add_argument(
        "-t", "--test", action="store_true", help="Run tests with examples"
    )
    parser.add_argument("-s", "--submit", action="store_true", help="Submit answer")
    parser.add_argument(
        "-p", "--part", type=int, choices=[1, 2], help="Specific part (1 or 2)"
    )

    args = parser.parse_args()

    # Validate arguments
    if not args.year or not args.day:
        parser.print_help()
        return

    # Execute command
    if args.add:
        create_day(args.year, args.day)
    else:
        run_day(args.year, args.day, args.test, args.part, args.submit)


if __name__ == "__main__":
    main()
