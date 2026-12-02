from collections import Counter
from pathlib import Path
import color_lookup
import part_01

def find_biggest_dist(start_abb: str, possible_moves: list[str]) -> str:
    cur_best_dist = 0
    cur_best_abb = ""
    
    for abb in possible_moves:
        distance = color_lookup.get_distance(start_abb, abb)
        if distance > cur_best_dist:
            cur_best_dist = distance
            cur_best_abb = abb
    
    return cur_best_abb

def reorder(instructions: str) -> str:
    reordered = ""
    current = "r"
    useable = Counter(list(instructions)).most_common()
    
    print(useable)

    
    for _ in range(len(instructions)):
        print(useable)
        biggest = find_biggest_dist(current, [x[0] for x in useable])
        reordered += biggest
        for i, (abb, count) in enumerate(useable):
            if abb == biggest:
                if count <= 1:
                    useable.remove((abb, count))
                else:
                    useable[i] = (abb, count - 1)
        
    
    return reordered

def solve(raw: str) -> int:
    rows = [x.strip() for x in raw.split('\n')]

    for row in rows:
        print(f"\nTotal Distance {part_01.calc_total_distance(reorder(row))}")


if __name__ == "__main__":
    print(solve(Path(__file__).with_name("input.txt").read_text(encoding="utf-8")))
