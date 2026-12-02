from pathlib import Path
import color_lookup

def calc_total_distance(instruction: str) -> int:
    total_distance = 0
    
    for i in range(len(instruction)):
        if i == 0:
            start_abb = color_lookup.COLOR_POS[0][1]
        else:
            start_abb = instruction[i-1]
        end_abb = instruction[i]

        print(f"{start_abb} -> {end_abb}", end=", ")

        total_distance += color_lookup.get_distance(start_abb, end_abb)

    return total_distance

def solve(raw: str) -> int:
    rows = [x.strip() for x in raw.split('\n')]

    for row in rows:
        print(f"\nTotal Distance {calc_total_distance(row)}")


if __name__ == "__main__":
    print(solve(Path(__file__).with_name("input.txt").read_text(encoding="utf-8")))
