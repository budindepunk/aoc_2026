f = open('day9_input', 'r')
lines = f.readlines()

width = len(lines[0].strip())
height = len(lines)

print(f'width {width} height {height}')

# grid[(cell)] = 'x'
grid = {}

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

def print_grid(grid):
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

# neighbors can be positive (can go there) or negative (cannot).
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

# i need at least two positive OR two negative to solve the cell
def try_solve(cell) -> bool:
    t = neighbor_type(cell, (cell[0], cell[1] - 1))
    r = neighbor_type(cell, (cell[0] + 1, cell[1]))
    b = neighbor_type(cell, (cell[0], cell[1] + 1))
    l = neighbor_type(cell, (cell[0] - 1, cell[1]))
    # |
    if (t == POS and b == POS) or (r == NEG and l == NEG):
        grid[cell] = '|'
        return True
    # -
    if (t == NEG and b == NEG) or (r == POS and l == POS):
        grid[cell] = '-'
        return True
    # J
    if (t == POS and l == POS) or (b == NEG and r == NEG):
        grid[cell] = 'J'
        return True
    # L
    if (t == POS and r == POS) or (b == NEG and l == NEG):
        grid[cell] = 'L'
        return True
    # 7
    if (b == POS and l == POS) or (t == NEG and r == NEG):
        grid[cell] = '7'
        return True
    # F
    if (b == POS and r == POS) or (t == NEG and l == NEG):
        grid[cell] = 'F'
        return True
    return False

# cells with at least 2 significant neighbors
def get_to_solve(grid) -> list:
    to_solve = []
    for k, v in grid.items():
        if v != '.':
            continue
        if count_neighbors(k) < 2:
            continue
        to_solve.append(k)
    return to_solve

old_grid = grid
print_grid(old_grid)

to_solve = get_to_solve(grid)
n0 = len(to_solve)
print(f'to solve has: {n0} items')

for i in range(len(to_solve) - 1):
    try_solve(to_solve[i])

print('\n\n')
print_grid(grid)