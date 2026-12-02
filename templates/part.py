from pathlib import Path


def solve(raw: str) -> int:
    raise NotImplementedError("Not Implemented")


if __name__ == "__main__":
    print(solve(Path(__file__).with_name("input.txt").read_text(encoding="utf-8")))
