import argparse
import ast
import runpy
import subprocess
import sys
import tempfile
from pathlib import Path

from aoc_utils import input_path, read_input


ROOT = Path(__file__).resolve().parent
TEMPLATE = ROOT / "templates" / "part.py"

# For backwards compatibility
SOLUTION_NAMES = {
    1: ("part_01.py", "first.py", "one.py", "01.py", "part1.py"),
    2: ("part_02.py", "second.py", "two.py", "02.py", "part2.py"),
}

# create new day from Template with input files
def create_day(year: int, day: int) -> list[Path]:
    day_dir = ROOT / str(year) / f"{day:02d}"
    day_dir.mkdir(parents=True, exist_ok=True)
    template = TEMPLATE.read_text(encoding="utf-8")
    created = []

    for part in (1, 2):
        if any((day_dir / name).exists() for name in SOLUTION_NAMES[part]):
            continue
        path = day_dir / f"part_{part:02d}.py"
        with path.open("x", encoding="utf-8") as file:
            file.write(template)
        created.append(path)

    for name in ("input.txt", "snippet.txt"):
        path = day_dir / name
        if not path.exists():
            with path.open("x", encoding="utf-8"):
                pass
            created.append(path)

    return created


def find_solution(year: int, day: int, part: int) -> Path:
    day_dir = ROOT / str(year) / f"{day:02d}"
    for name in SOLUTION_NAMES[part]:
        path = day_dir / name
        if path.is_file():
            return path
    raise FileNotFoundError(f"no part {part} solution found in {day_dir}")


def accepts_input(path: Path) -> bool:
    tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    return any(isinstance(node, ast.FunctionDef) and node.name == "solve" for node in tree.body)


def run_legacy(solution: Path, year: int, source: str) -> int:
    """Run the old scripts with thier expected relative paths and optional sample input"""
    selected = input_path(solution, source)
    if not selected.is_file():
        raise FileNotFoundError(selected)

    with tempfile.TemporaryDirectory(prefix="aoc-") as temporary:
        workspace = Path(temporary)
        day_dir = workspace / str(year) / solution.parent.name if year == 2022 else workspace
        day_dir.mkdir(parents=True, exist_ok=True)
        aliases = {"input.txt", "test.txt", "testInput.txt", "snippet.txt"}
        for entry in solution.parent.iterdir():
            if entry.name not in aliases:
                (day_dir / entry.name).symlink_to(entry)
        for name in aliases:
            (day_dir / name).symlink_to(selected)
        cwd = workspace if year == 2022 else day_dir
        return subprocess.run([sys.executable, str(solution)], cwd=cwd, check=False).returncode


def new_main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description="Create a day from the solution template.")
    parser.add_argument("year", type=int, help="puzzle year, e.g. 2026")
    parser.add_argument("day", type=int, help="puzzle day, e.g. 2")
    args = parser.parse_args(argv)
    if args.year < 2015 or not 1 <= args.day <= 25:
        parser.error("2015 <= year and 1 <= day <= 25")

    try:
        created = create_day(args.year, args.day)
    except OSError as error:
        parser.error(str(error))

    if created:
        for path in created:
            print(f"Created {path.relative_to(ROOT)}")
    else:
        print(f"{args.year}/{args.day:02d} already has its solution and input files")
    return 0


def main() -> int:
    if sys.argv[1:2] == ["new"]:
        return new_main(sys.argv[2:])

    parser = argparse.ArgumentParser(
        description=__doc__,
        epilog="Create a day with: python aoc.py new YEAR DAY",
    )
    parser.add_argument("year", type=int, help="puzzle year, e.g. 2026")
    parser.add_argument("day", type=int, help="puzzle day, e.g. 1")
    parser.add_argument("part", type=int, choices=(1, 2), help="solution part")
    parser.add_argument(
        "--source", default="input", metavar="NAME",
        help="read NAME.txt next to the solution (default: input)",
    )
    args = parser.parse_args()

    if args.year < 2015 or not 1 <= args.day <= 25:
        parser.error("2015 <= year and 1 <= day <= 25")

    try:
        solution = find_solution(args.year, args.day, args.part)
        modern = accepts_input(solution)
        if modern:
            raw = read_input(solution, args.source)
        else:
            input_path(solution, args.source)
    except (FileNotFoundError, ValueError) as error:
        parser.error(str(error))

    if modern:
        original_path = sys.path[:]
        sys.path.insert(0, str(solution.parent))
        try:
            solve = runpy.run_path(str(solution), run_name="aoc_solution")["solve"]
            result = solve(raw)
        finally:
            sys.path[:] = original_path
        if result is not None:
            print(result)
        return 0

    try:
        return run_legacy(solution, args.year, args.source)
    except FileNotFoundError as error:
        parser.error(str(error))


if __name__ == "__main__":
    raise SystemExit(main())
