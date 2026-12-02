from collections import Counter
from pathlib import Path
import color_lookup
import part_01
import math

def find_biggest_dist(start_abb: str, possible_moves: list[str]) -> tuple[str, int]:
    cur_best_dist = 0
    cur_best_abb = ""
    
    for abb in possible_moves:
        distance = color_lookup.get_distance(start_abb, abb)
        if distance > cur_best_dist:
            cur_best_dist = distance
            cur_best_abb = abb
    
    return cur_best_abb, cur_best_dist

def reorder(instructions: str) -> int:
    total_distance = 0
    current = "r"
    useable = Counter(list(instructions)).most_common()
    
    for _ in range(len(useable)):
        abb, dist = find_biggest_dist(current, [x[0] for x in useable])
        amount = math.fsum([x[1] for x in useable if x[0] == abb])
        total_distance += dist + (6 * (amount - 1))
        useable.remove((abb, amount))
        current = abb
        
    return total_distance

def solve(raw: str) -> int:
    rows = [x.strip() for x in raw.split('\n')]

    for row in rows:
        distance = reorder(row)
        print(f"\nTotal Distance {distance}")
        


if __name__ == "__main__":
    print(solve(Path(__file__).with_name("input.txt").read_text(encoding="utf-8")))
