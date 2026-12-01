from typing import Literal
from collections import Counter
import math, os

__location__ = os.path.realpath(
    os.path.join(os.getcwd(), os.path.dirname(__file__)))

def main(fileType: Literal["snippet", "input"] = "input"):
    with open(os.path.join(__location__, f"./{fileType}.txt"), "r", encoding="utf-8") as f:
        raw = f.read().split('\n')
        
    counter = Counter(raw)
    
    ordered_elements = [int(item) for item, count in counter.most_common()[::-1][:3]]
    
    print(ordered_elements)
        
    print(math.prod(ordered_elements))
        
        
        

if __name__ == "__main__":
    main()