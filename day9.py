# idea: dictionary
# coordinates: [list of neighbors].

# grid[(1, 1)] = ['#', '.', '.', 'J']
# to make it easy i can have fixed indexes like this:
# center = 0
# top = 1
# right = 2
# bottom = 3
# left = 4
# and i can do for example
# grid[(x, y)][left] to get what's on its left
# if i modify grid[(1, 1)][center] = 'x'
# i also add 'x' to the correct neighbor spot in all its neighbors

from collections import defaultdict

f = open('day9_input', 'r')
lines = f.readlines()

width = len(lines[0].strip())
height = len(lines)

print(f'width {width} height {height}')

# grid[(cell)] = 'x'
grid = {}
# significant_neighbors[(cell)] = [(cell2), (cell3), ...]
# cells that have something other than '.'. Edges are significant
significant_neighbors = defaultdict(list)

# make grid
y = 0
while y < height:
    lines[y].strip('\n')
    x = 0
    while x < width:
        cell = (x, y)
        grid[cell] = lines[y][x]
        x +=1
    y += 1

def print_grid():
    y = 0
    while y < height:
        x = 0
        print_line = ''
        while x < width:
            print_line += grid[(x, y)] + str(len(significant_neighbors[(x,y)])) + ' '
            x += 1
        print(print_line)
        y += 1

# go through grid, check neighbors
def update_neighbors():
    y = 0
    while y < height:
        x = 0
        while x < width:
            cell = (x, y)
            # imagine 5,5
            # left: 4,5
            if (x - 1 < 0) or grid[(x-1, y)] != '.':
                significant_neighbors[(cell)].append((x-1, y))
            # right: 6,5
            if (x + 1 >= width) or grid[(x+1, y)] != '.':
                significant_neighbors[(cell)].append((x+1, y))
            # top: 5,4
            if (y - 1 < 0) or grid[(x, y-1)] != '.':
                significant_neighbors[(cell)].append((x, y-1))
            # bottom: 5,6
            if (y + 1 >= height) or grid[(x, y+1)] != '.':
                significant_neighbors[(cell)].append((x, y+1))
            x += 1
        y += 1

# neighbors can be positive (can go there) or negative (cannot).
# i need at least two positive OR two negative to solve the cell


update_neighbors()
print_grid()