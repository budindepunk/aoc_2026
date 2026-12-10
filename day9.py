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

# count significant neighbors
# x and y are flipped here but it works
# DON'T TOUCH
def count_neighbors(cell: tuple):
    count = 0
    x, y = cell[0], cell[1]
    if (x - 1 < 0) or grid[(x-1, y)] != '.':
        count += 1
    if (x + 1 >= width) or grid[(x+1, y)] != '.':
        count += 1
    if (y - 1 < 0) or grid[(x, y-1)] != '.':
        count += 1
    if (y + 1 >= height) or grid[(x, y+1)] != '.':
        count += 1
    return count

# neighbors can be positive (can go there) or negative (cannot).
# determine whether a neighbor is positive, negative or nothing ('.')
POS = 1
NEG = 2
NUL = 0

def neighbor_type(cell: tuple, neig: tuple, grid):
    if neig[0] < 0 or neig[1] < 0 or neig[0] >= width or neig[1] >= height:
        return NEG
    if grid[neig] == '.':
        return NUL
    if grid[neig] == '#':
        return NEG
    if neig[0] - cell[0] == 1:
        # neigh to the right.
        if grid[neig] == '-' or grid[neig] == '7' or grid[neig] == 'J':
            return POS
        if grid[neig] == '|' or grid[neig] == 'F' or grid[neig] == 'L':
            return NEG
    if cell[0] - neig[0] == 1:
        # neigh to the left.
        if grid[neig] == '-' or grid[neig] == 'F' or grid[neig] == 'L':
            return POS
        if grid[neig] == '|' or grid[neig] == '7' or grid[neig] == 'J':
            return NEG
    if neig[1] - cell[1] == 1:
        # neigh to the bottom.
        if grid[neig] == '|' or grid[neig] == 'J' or grid[neig] == 'L':
            return POS
        if grid[neig] == '-' or grid[neig] == 'F' or grid[neig] == '7':
            return NEG
    if cell[1] - neig[1] == 1:
        # neigh to the top.
        if grid[neig] == '|' or grid[neig] == 'F' or grid[neig] == '7':
            return POS
        if grid[neig] == '-' or grid[neig] == 'J' or grid[neig] == 'L':
            return NEG

# i need at least two positive OR two negative to solve the cell
def try_solve(cell, grid) -> bool:
    t = neighbor_type(cell, (cell[0], cell[1] - 1), grid)
    r = neighbor_type(cell, (cell[0] + 1, cell[1]), grid)
    b = neighbor_type(cell, (cell[0], cell[1] + 1), grid)
    l = neighbor_type(cell, (cell[0] - 1, cell[1]), grid)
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

# solve
def solve_part1(grid):
    while True:
        to_solve = get_to_solve(grid)
        n0 = len(to_solve)
        # print(f'to solve has: {n0} items')
        for i in range(len(to_solve)):
            try_solve(to_solve[i], grid)
        to_solve = get_to_solve(grid)
        n1 = len(to_solve)
        if n0 == n1:
            break
    return

# solve_part1(grid)
# print_grid(grid)

# calculate time
costs = {
        '|': 2,
        '-': 3,
        'F': 5,
        '7': 7,
        'L': 11,
        'J': 13,
    }

def calculate_time(grid):
    total = 0
    for k, v in grid.items():
        if v == '#' or v == '.':
            continue
        factor = 1 + k[1] + (k[0] * 1000)
        total += factor * costs[v]
    return(total)

solve_part1(grid)
print_grid(grid)
print(f'part 1: {calculate_time(grid)} microseconds\n\n')
# part 2: add parts to make the circuit a closed loop.
# start top left corner, pick a direction,
# if i've been here before:
# 1) if it's not start_point, backtrack
# 2) if it's start_point:
#   1) check there are not '.'. if there are, backtrack
#   2) if not, done! (verify?)
# if i hit '.':
# 1) try_solve(cell). if not,
# 2) get_possible_options(cell) -> if no possible options, backtrack
# 3) for each in possible_options, move on

# sherlock holmes
def get_possible_options(cell, grid) -> set:
    all_options = set(['F', '7', 'L', 'J', '|', '-'])
    impossible_options = set()
    t = neighbor_type(cell, (cell[0], cell[1] - 1), grid)
    r = neighbor_type(cell, (cell[0] + 1, cell[1]), grid)
    b = neighbor_type(cell, (cell[0], cell[1] + 1), grid)
    l = neighbor_type(cell, (cell[0] - 1, cell[1]), grid)

    if t == NEG:
        impossible_options.update(['L', 'J', '|'])
    if r == NEG:
        impossible_options.update(['L', '-', 'F'])
    if b == NEG:
        impossible_options.update(['F', '7', '|'])
    if l == NEG:
        impossible_options.update(['7', '-', 'J'])

    if t == POS:
        impossible_options.update(['7', '-', 'F'])
    if r == POS:
        impossible_options.update(['7', '|', 'J'])
    if b == POS:
        impossible_options.update(['J', '-', 'L'])
    if l == POS:
        impossible_options.update(['L', '|', 'F'])

    possible_options = all_options - impossible_options
    return possible_options

def came_from_direction(curr, prev):
    if prev == (curr[0], curr[1] + 1):
        return 'b'
    if prev == (curr[0], curr[1] - 1):
        return 't'
    if prev == (curr[0] - 1, curr[1]):
        return 'l'
    if prev == (curr[0] + 1, curr[1]):
        return 'r'

def go_dir(curr: tuple, dir) -> tuple:
    if dir == 't':
        return (curr[0], curr[1] - 1)
    if dir == 'b':
        return (curr[0], curr[1] + 1)
    if dir == 'r':
        return (curr[0] + 1, curr[1])
    if dir == 'l':
        return (curr[0] - 1, curr[1])

def get_cycle_length(grid):
    curr = (0, 0)
    prev = (0, 1)
    seen = set()
    while curr not in seen:
        seen.add(curr)
        dir = grid[curr]
        came_from = came_from_direction(curr, prev)
        prev = curr
        #print(curr, prev, dir, came_from)
        if dir == '.':
            return 0
        if dir == '7':
            if came_from == 'l':
                curr = go_dir(curr, 'b')
            if came_from == 'b':
                curr = go_dir(curr, 'l')
        if dir == 'F':
            if came_from == 'r':
                curr = go_dir(curr, 'b')
            if came_from == 'b':
                curr = go_dir(curr, 'r')
        if dir == 'J':
            if came_from == 'l':
                curr = go_dir(curr, 't')
            if came_from == 't':
                curr = go_dir(curr, 'l')
        if dir == 'L':
            if came_from == 'r':
                curr = go_dir(curr, 't')
            if came_from == 't':
                curr = go_dir(curr, 'r')
        if dir == '|':
            if came_from == 't':
                curr = go_dir(curr, 'b')
            if came_from == 'b':
                curr = go_dir(curr, 't')
        if dir == '-':
            if came_from == 'l':
                curr = go_dir(curr, 'r')
            if came_from == 'r':
                curr = go_dir(curr, 'l')
    return len(seen)

amt_hashtags = sum(v == '#' for v in grid.values())
print('hashtags:', amt_hashtags)

def solve_part2(grid):
    for k, v in grid.items():
        if v != '.':
            continue
        options = get_possible_options(k, grid)
        if len(options) == 0:
            return False
        for op in options:
            grid[k] = op
            if solve_part2(grid):
                return True
            grid[k] = '.'

    # cycle_length = get_cycle_length(grid)
    # print(cycle_length)
    # if (cycle_length != (width * height) - amt_hashtags):
    #     return False
    #
    # print_grid(grid)
    # print()
    return True

solve_part2(grid)
# print_grid(grid)
# print(f'part 2: {calculate_time(grid)} microseconds\n\n')

