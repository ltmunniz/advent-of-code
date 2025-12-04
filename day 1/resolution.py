

def rotate_lock(start: int, rotate: str):
    
    direction = "R" if rotate.startswith("R") else "L"
    count = int(rotate.split(direction)[1])
    
    if direction == "R":
        total = start + count
    if direction == "L":
        total = start - count
    
    return total % 100

def rotate_lock_value(start: int, rotate: str):
    
    direction = "R" if rotate.startswith("R") else "L"
    count = int(rotate.split(direction)[1])
    
    if direction == "R":
        total = start + count
        return total // 100
    if direction == "L":
        total = start - count
        res = total // 100
        if res < 0:
            return res * -1
    
        return res
    


if __name__ == "__main__":
    input = []
    
    with open("input.txt") as f:
        input = (f.read()).split("\n")
        
    start = 50
    result = 0
    for item in input:
        start = rotate_lock(start, item)
        if start == 0:
            result += 1

    print(f"Part 1 result: {result}")
    
    start = 50
    count = 0
    for item in input:
        count += rotate_lock_value(start, item)
        start = rotate_lock(start, item)
        
    print(f"Part 2 result: {count}")