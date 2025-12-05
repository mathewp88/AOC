# Advent of Code Solutions

My solutions for [Advent of Code](https://adventofcode.com/) challenges, organized by year with a streamlined CLI for running, testing, and submitting solutions.

## Features

- **Quick Setup**: Automatic template generation for new days
- **Testing**: Run examples before solving with real input
- **Auto-Submit**: Submit answers directly from the CLI
- **Clean Structure**: Year-based organization with consistent patterns

## Setup

This project uses [uv](https://github.com/astral-sh/uv) for fast, reliable Python package management.

### Prerequisites

- Python 3.8+
- [uv](https://github.com/astral-sh/uv) package manager
- [Advent of Code session cookie](https://github.com/wimglenn/advent-of-code-wim/issues/1)

### Installation

```bash
# Clone the repository
git clone <your-repo-url>
cd advent-of-code

# Create virtual environment and install dependencies
uv sync
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Optionally if you don't want to insatall uv, you can install deps with pip
pip install advent-of-code-data

# Set your AOC session token
export AOC_SESSION=your_session_cookie_here
```

## Important: Usage Rules

***Please be responsible with how you use this repository.***

- ***Keep your AOC token private*** - Never commit your token to git or share it publicly
- ***Don't spam the servers*** - AOC runs on a single server. Avoid rapid automated requests
- ***Rate limiting*** - The `advent-of-code-data` library handles rate limiting, but be mindful
- ***ALWAYS TEST FIRST*** - Use `-t` flag to verify with examples before submitting answers, helps reduce load on AOC

##  Usage

### Create a New Day

```bash
python aoc.py -a 2025 1
# Creates: 2025/01.py with template
```

### Run Solutions

```bash
# Run both parts with real input
python aoc.py 2025 1

# Run specific part
python aoc.py 2025 1 -p 1
```

### Test with Examples

```bash
# Test all examples for both parts
python aoc.py -t 2025 1

# Test specific part
python aoc.py -t 2025 1 -p 1
```

### Submit Answers

```bash
# Submit part 1
python aoc.py -s 2025 1 -p 1

# Submit part 2
python aoc.py -s 2025 1 -p 2
```

## Project Structure

```
advent-of-code/
├── aoc.py              # Main CLI script
├── aoc_helper.py       # Helper library for testing/submission
├── 2025/
│   ├── 01.py
│   ├── 02.py
│   └── ...
├── 2024/
│   └── ...
└── README.md
```

## Solution Template

Each day follows this structure:

```python
"""
Advent of Code 2025 - Day 1
"""

def part1(input_str: str) -> int:
    """Solve part 1"""
    lines = input_str.strip().splitlines()
    # Your solution here
    return 0

def part2(input_str: str) -> int:
    """Solve part 2"""
    lines = input_str.strip().splitlines()
    # Your solution here
    return 0

if __name__ == "__main__":
    from aoc_helper import run
    run(2025, 1, part1, part2)
```

## Commands Reference

| Command | Description |
|---------|-------------|
| `aoc.py -a <year> <day>` | Create new day template |
| `aoc.py <year> <day>` | Run both parts with real input |
| `aoc.py <year> <day> -p <1\|2>` | Run specific part |
| `aoc.py -t <year> <day>` | Test all examples |
| `aoc.py -t <year> <day> -p <1\|2>` | Test specific part |
| `aoc.py -s <year> <day> -p <1\|2>` | Submit answer |

## Credits

- **[Advent of Code](https://adventofcode.com/)** by [Eric Wastl](https://twitter.com/ericwastl) - The amazing yearly programming challenge
- **[advent-of-code-data](https://github.com/wimglenn/advent-of-code-data)** by [wimglenn](https://github.com/wimglenn) - Python library for AOC data access and submission

## License

Solutions are my own. Advent of Code is created by Eric Wastl and puzzle text/inputs are © Advent of Code.

---

⭐ Star this repo if you find it helpful! Happy coding!
