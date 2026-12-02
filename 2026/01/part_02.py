from collections import Counter
from math import prod
from pathlib import Path



def solve(raw: str) -> None:
    counts = Counter(raw.splitlines())
    ordered_elements = [int(item) for item, _ in counts.most_common()[::-1][:3]]

    print(ordered_elements)
    print(prod(ordered_elements))


if __name__ == "__main__":
    solve(Path(__file__).with_name("input.txt").read_text(encoding="utf-8"))
