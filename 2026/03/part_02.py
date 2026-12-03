from pathlib import Path
from part_01 import get_max_min, convert_to_pos

def belongs_to_squares(rows, x, y, max_x) -> int:
    distances = []
    squares = 0
    
    for x_pos in range(x + 1, max_x + 1):
        if x == x_pos:
            continue
        
        if (x_pos, y) in rows:
            distances.append(x_pos - x)
    for dis in distances:
        if (x + dis, y) in rows and (x, y+dis) in rows and (x + dis, y + dis) in rows:
            squares += 1
            
    return squares
        


def find_squares(rows: list[str]) -> list[tuple[int, int, int, int]]:
    # found_squares: list[tuple[int, int, int, int]] = []
    pos = convert_to_pos(rows)
    
    max_x, max_y, min_x, min_y = get_max_min(pos)
    
    squares = 0
    
    for (x,y) in pos:
        squares += belongs_to_squares(rows=pos, x=x, y=y, max_x=max_x)
    
    return squares


def solve(raw: str) -> int:
    inputs = raw.split('\n')
    del inputs[-1]
    
    if inputs.count("") > 1:
        snippets = [[]]
        for row in inputs:
            if row == "":
                snippets.append([])
            else:
                snippets[-1].append(row)
                
        inputs = snippets
        
    else:
        inputs = [inputs]
        
    for i in inputs:
        # return find_squares(i)
        print(find_squares(i))


if __name__ == "__main__":
    print(solve(Path(__file__).with_name("input.txt").read_text(encoding="utf-8")))
