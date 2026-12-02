from pathlib import Path
from pprint import pprint as print
from collections import Counter
import math

path = Path.cwd() / "2026/Day1input.txt"
content = path.read_text(encoding="utf-8")

example_input = \
    """57
    57
    55
    57
    76
    78
    57
    45
    43
    78
    43
    76
    43
    78
    57
    45
    57
    76
    43
    43
    76"""

example_data = [int(line) for line in example_input.splitlines()]

top_nums = [num for num, count in Counter(example_data).most_common(3)]
print(f"Example output: {math.prod(top_nums)}")

puzzle_data = [int(line) for line in content.splitlines()]
puzzle_count = Counter(puzzle_data)
top_puzz_nums = [num for num, count in puzzle_count.most_common(3)]
print(f"Puzzle output: {math.prod(top_puzz_nums)}")

print(f"Least Common: {math.prod([num for num, count in puzzle_count.most_common()][-3:])}")