import re
from pathlib import Path


def input_path(solution_file: str | Path, source: str = "input") -> Path:
    """Find a the .txt file named `source` in the same dir as the solution"""
    if not re.fullmatch(r"[A-Za-z0-9_-]+", source):
        raise ValueError("source must be a file stem such as 'input' for 'input.txt'")
    return Path(solution_file).resolve().parent / f"{source}.txt"


def read_input(solution_file: str | Path, source: str = "input") -> str:
    """Get content of the file"""
    return input_path(solution_file, source).read_text(encoding="utf-8")
