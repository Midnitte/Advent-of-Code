from pathlib import Path
from pprint import pprint as print

path = Path.cwd() / "2026/Day2input.txt"
content = path.read_text(encoding="utf-8")

path = "roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv"

travel_instruc = "vvvvvv"
starting_pos = 0
exmp_result = 0
for char in travel_instruc:
    starting_pos = path.find(char, starting_pos+1)
    exmp_result = starting_pos
print(f"Example result: {exmp_result}")
path = path * len(content)
starting_pos = 0
exmp_result = 0
for char in content:
    starting_pos = path.find(char, starting_pos+1)
    exmp_result = starting_pos
print(f"Example result: {exmp_result}")

