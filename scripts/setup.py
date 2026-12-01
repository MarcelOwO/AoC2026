import os
from pathlib import Path

print("Start setup")


inputs_path = Path.cwd() / "src" / "aoc2026" / "inputs"
days_path = Path.cwd() / "src" / "aoc2026" / "days"

default_code = """def run(text:str):
    pass
"""


for i in range(1, 26):
    input_file_path = inputs_path / f"input{i:02d}.txt"
    day_file_path = days_path / f"day{i:02d}.py"

    input_file_path.touch(exist_ok=True)

    if not day_file_path.exists() or day_file_path.stat().st_size == 0:
        day_file_path.write_text(default_code, encoding="utf-8")
