COLOR_POS = [
    (1, "r"),
    (2, "o"),
    (3, "y"),
    (4, "g"),
    (5, "b"),
    (6, "v")
]
COLOR_ABB = [i[1] for i in sorted(COLOR_POS)]

def get_pos_from_abb(abbriviation: str) -> int:
    for color in COLOR_POS:
        if color[1] == abbriviation:
            return color[0]
        
    return -1

def get_distance(start: str, end: str) -> int:
    start_pos = get_pos_from_abb(start)
    end_pos = get_pos_from_abb(end)
    
    if start_pos == -1 or end_pos == -1:
        raise ValueError("wrong abbriviation")
    
    
    if start_pos >= end_pos:
        end_pos += len(COLOR_POS)
        
    distance = end_pos - start_pos

    return distance
    

if __name__ == "__main__":
    colors = COLOR_ABB
    
    print(f"{'Start / End':<15}", end="")
    for color in colors:
        print(f"{str(color):>12}", end="")
    print()

    for i in colors:
        print(f"{str(i):<15}", end="")

        for j in colors:
            print(f"{get_distance(i, j):>12}", end="")

        print()