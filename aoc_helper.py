"""
AOC Helper Library - Called by individual day solutions
"""

import sys
from typing import Callable
from aocd.models import Puzzle


def test_examples(puzzle: Puzzle, solve_func: Callable, part: int) -> bool:
    """Test solution against examples"""
    answer_key = 'answer_b' if part == 2 else 'answer_a'
    
    if not puzzle.examples:
        print(f"⚠ No examples found for part {part}")
        return True
    
    passed = 0
    failed = 0
    
    for i, example in enumerate(puzzle.examples):
        expected = getattr(example, answer_key)
        if expected is None:
            continue
        
        try:
            result = solve_func(example.input_data)
            
            if str(result) == expected:
                print(f"✓ Example {i+1}: {result}")
                passed += 1
            else:
                print(f"✗ Example {i+1}: Got {result}, expected {expected}")
                print(f"Input preview: \n{example.input_data[:100]}...")
                failed += 1
        except Exception as e:
            print(f"✗ Example {i+1}: Error - {e}")
            failed += 1
    
    print(f"\n{'='*50}")
    status = "PASS" if passed else "FAIL"
    print(f"Part {part}: {status}")
    print(f"{'='*50}\n")
    
    return failed == 0


def solve_and_print(puzzle: Puzzle, solve_func: Callable, part: int) -> any:
    """Solve with real input and print result"""
    try:
        result = solve_func(puzzle.input_data)
        print(f"Part {part}: {result}")
        return result
    except Exception as e:
        print(f"✗ Part {part} failed: {e}")
        import traceback
        traceback.print_exc()
        return None


def submit_answer(puzzle: Puzzle, result: any, part: int):
    """Submit answer to AOC"""
    if result is None:
        print("✗ Cannot submit - no result to submit")
        return False
    
    try:
        if part == 1:
            puzzle.answer_a = result
        else:
            puzzle.answer_b = result
        print(f"✓ Part {part} submitted: {result}")
        return True
    except Exception as e:
        print(f"✗ Submission failed: {e}")
        return False


def run(year: int, day: int, part1_func: Callable, part2_func: Callable):
    """Main entry point called by day solutions"""
    
    # Parse arguments
    test_mode = "-t" in sys.argv or "--test" in sys.argv
    submit_mode = "-s" in sys.argv or "--submit" in sys.argv
    
    # Get specific part if requested
    part = None
    if "-p" in sys.argv:
        idx = sys.argv.index("-p")
        if idx + 1 < len(sys.argv):
            part = int(sys.argv[idx + 1])
    elif "--part" in sys.argv:
        idx = sys.argv.index("--part")
        if idx + 1 < len(sys.argv):
            part = int(sys.argv[idx + 1])
    
    # Load puzzle
    puzzle = Puzzle(year=year, day=day)
    
    print(f"\n{'='*50}")
    print(f"Advent of Code {year} - Day {day}")
    print(f"{'='*50}\n")
    
    # TEST MODE
    if test_mode:
        parts_to_test = [part] if part else [1, 2]
        all_passed = True
        
        for p in parts_to_test:
            func = part1_func if p == 1 else part2_func
            print(f"Testing Part {p}...")
            passed = test_examples(puzzle, func, p)
            all_passed = all_passed and passed
        
        sys.exit(0 if all_passed else 1)
    
    # SUBMIT MODE
    elif submit_mode:
        if not part:
            print("✗ Must specify part with -p <1|2> when submitting")
            sys.exit(1)
        
        func = part1_func if part == 1 else part2_func
        result = solve_and_print(puzzle, func, part)
        
        if result is not None:
            submit_answer(puzzle, result, part)
    
    # RUN MODE (default)
    else:
        if part:
            # Run specific part
            func = part1_func if part == 1 else part2_func
            solve_and_print(puzzle, func, part)
        else:
            # Run both parts
            result1 = solve_and_print(puzzle, part1_func, 1)
            print()
            result2 = solve_and_print(puzzle, part2_func, 2)
    
    print()
