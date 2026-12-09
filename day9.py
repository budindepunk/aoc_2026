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
    x = 0
    while x < height:
        y = 0
        print_line = ''
        while y < width:
            print_line += grid[(y, x)] + ' '
            y += 1
        print(print_line)
        x += 1

# go through grid, check neighbors
# x and y are flipped here but it works
# DON'T TOUCH
def count_neighbors(cell: tuple):
    count = 0
    x, y = cell[0], cell[1]
    # imagine 5,5
    # left: 4,5
    if (x - 1 < 0) or grid[(x-1, y)] != '.':
        count += 1
            # right: 6,5
    if (x + 1 >= width) or grid[(x+1, y)] != '.':
        count += 1
            # top: 5,4
    if (y - 1 < 0) or grid[(x, y-1)] != '.':
        count += 1
            # bottom: 5,6
    if (y + 1 >= height) or grid[(x, y+1)] != '.':
        count += 1
    return count

# determine whether a neighbor is positive, negative or nothing ('.')
POS = 1
NEG = 2
NUL = 0

def neighbor_type(cell: tuple, neig: tuple):
    if neig[0] < 0 or neig[1] < 0 or neig[0] >= width or neig[1] >= height:
        return NEG
    if grid[neig] == '.':
        return NUL
    if grid[neig] == '#':
        return NEG
    if neig[0] - cell[0] == 1:
        # neigh to the right.
        # positives are -, 7, J
        if grid[neig] == '-' or grid[neig] == '7' or grid[neig] == 'J':
            return POS
        # negatives are |, F, L
        if grid[neig] == '|' or grid[neig] == 'F' or grid[neig] == 'L':
            return NEG
    if cell[0] - neig[0] == 1:
        # neigh to the left.
        # positives are -, F, L
        if grid[neig] == '-' or grid[neig] == 'F' or grid[neig] == 'L':
            return POS
        # negatives are |, 7, J
        if grid[neig] == '|' or grid[neig] == '7' or grid[neig] == 'J':
            return NEG
    if neig[1] - cell[1] == 1:
        # neigh to the bottom.
        # positives are |, J, L
        if grid[neig] == '|' or grid[neig] == 'J' or grid[neig] == 'L':
            return POS
        # negatives are -, F, 7
        if grid[neig] == '-' or grid[neig] == 'F' or grid[neig] == '7':
            return NEG
    if cell[1] - neig[1] == 1:
        # neigh to the top.
        # positives are |, F, 7
        if grid[neig] == '|' or grid[neig] == 'F' or grid[neig] == '7':
            return POS
        # negatives are -, J, L
        if grid[neig] == '-' or grid[neig] == 'J' or grid[neig] == 'L':
            return NEG


# neighbors can be positive (can go there) or negative (cannot).
# i need at least two positive OR two negative to solve the cell

# cells with at least 2 significant neighbors
to_solve = []
for k, v in grid.items():
    if v != '.':
        continue
    if count_neighbors(k) < 2:
        continue
    to_solve.append(k)

print_grid()
print(to_solve)

print(grid[(width - 1, height - 1)]) # has a significant L neighbor to the left

def eval_neighbors(cell):
    t = (cell[0], cell[1] - 1)
    r = (cell[0] + 1, cell[1])
    b = (cell[0], cell[1] + 1)
    l = (cell[0] - 1, cell[1])
    dirs = {'t': t, 'r': r, 'b': b, 'l': l}
    for k, v in dirs.items():
        print(f'to the {k} -> {neighbor_type(cell, v)}')

eval_neighbors((4, 3))