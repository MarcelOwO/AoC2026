import argparse
import importlib
from pathlib import Path


def main():
    print("OwO")
    parser = argparse.ArgumentParser()
    parser.add_argument("day", type=int, choices=range(1, 26))
    day = parser.parse_args().day

    input_path = Path(__file__).resolve().parent / "inputs" / f"input{day:02d}.txt"

    text = input_path.read_text(encoding="utf-8")

    module = importlib.import_module(f"aoc2026.days.day{day:02d}")

    module.run(text)


if __name__ == "__main__":
    main()
