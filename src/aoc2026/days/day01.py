from collections import Counter
from math import prod


def run(text: str):
    better_run(text)


def owo(text):
    ids = {}

    for line in text.splitlines():
        line = line.strip()
        num = int(line)
        ids[num] = ids.get(num, 0) + 1

    print(len(ids))

    counts = sorted(ids.items(), key=lambda x: x[1], reverse=True)

    highest = dict(counts[:3])
    smallest = dict(counts[-3:])
    max = 1
    min = 1

    print(highest)
    print(smallest)

    for key in highest:
        max *= key

    for key in smallest:
        min *= key

    print(f"max: {max}", f"min: {min}")


def better_run(text: str) -> None:
    ids = Counter(map(int, text.splitlines()))
    counts = ids.most_common()
    highest = dict(counts[:3])
    smallest = dict(counts[-3:])
    print(smallest)
    print(highest)
    print(f"max: {prod(highest)}", f"min: {prod(smallest)}")
