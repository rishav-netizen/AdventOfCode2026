file = open("../map.txt", "r")

grid: list = []
lines = [line.rstrip('\n') for line in file] #removes the white spaces from the right end of the string

file.close()

height: int = len(lines)
width: int = len(lines[0])

for x in range(width):
    this_line = []
    for y in range(height):
        this_line.append(lines[y][x])
    grid.append(this_line)

hashmap: list = [[0 for _ in range(height)] for _ in range(width)]# quite literally LOL cuz 'hash'

for x in range(width):
    for y in range(height):
        if(grid[x][y] == '#'):
            hashmap[x][y] = 1 

squares: int = 0

for x in range(width):
    for y in range(height):
        if(hashmap[x][y] == 1):
            for side in range(1, min(width - x, height - y)): #side is the length of square's side
                if (hashmap[x + side][y] and hashmap[x][y + side] and hashmap[x + side][y + side]):
                    squares += 1

print(squares)

