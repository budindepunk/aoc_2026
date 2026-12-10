f = open('day9_input', 'r')
lines = f.readlines()

width = len(lines[0].strip())
height = len(lines)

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

print(f'width {width} height {height}')
amt_hashtags = sum(v == '#' for v in grid.values())
final_loop_len = (width * height) - amt_hashtags
print(f'final loop will be of len', final_loop_len)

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
    # if same id -> NEG ?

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

# if a cell doesnt have two pos neighbors, its not in a loop
def get_positive_neighbors(cell, grid) -> list:
    ret = []
    if (neighbor_type(cell, (cell[0], cell[1] - 1), grid) == POS):
        ret.append((cell[0], cell[1] - 1)) # top
    if (neighbor_type(cell, (cell[0] + 1, cell[1]), grid) == POS):
        ret.append((cell[0] + 1, cell[1])) # right
    if (neighbor_type(cell, (cell[0], cell[1] + 1), grid) == POS):
        ret.append((cell[0], cell[1] + 1)) # bottom
    if (neighbor_type(cell, (cell[0] - 1, cell[1]), grid) == POS):
        ret.append((cell[0] - 1, cell[1])) # left
    return ret

def get_negative_neighbors(cell, grid) -> list:
    ret = []
    if (neighbor_type(cell, (cell[0], cell[1] - 1), grid) == NEG):
        ret.append((cell[0], cell[1] - 1)) # top
    if (neighbor_type(cell, (cell[0] + 1, cell[1]), grid) == NEG):
        ret.append((cell[0] + 1, cell[1])) # right
    if (neighbor_type(cell, (cell[0], cell[1] + 1), grid) == NEG):
        ret.append((cell[0], cell[1] + 1)) # bottom
    if (neighbor_type(cell, (cell[0] - 1, cell[1]), grid) == NEG):
        ret.append((cell[0] - 1, cell[1])) # left
    return ret

def get_cycle_length(curr, grid):
    pos_neighs = get_positive_neighbors(curr, grid)
    if len(pos_neighs) == 0:
        return 0
    prev = pos_neighs[0] # choose one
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

def are_there_bad_loops(grid):
    for k, v in grid.items():
        c = get_cycle_length(k, grid)
        if c != 0:
            if c == final_loop_len:
                return False
            print('one loop of len', c)
            return True
    return False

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
    # if its only one, dont continue
    if len(possible_options) == 1:
        return possible_options

    # also rule out whichever would create a loop
    for op in possible_options:
        grid[cell] = op
        cycle_len = get_cycle_length(cell, grid)
        # creates a loop now?
        if (cycle_len != 0):
            if (cycle_len != final_loop_len):
                impossible_options.add(op)
                # ill never be here with more than 2 possible options. if one is out, leave
                break
        # does it force any other loops to be created in the next round?
        new_knowable = get_knowable(grid)
        new_solvable = get_solvable(new_knowable)
        for i in new_solvable:
            if (try_solve(i, grid)):
                #if (are_there_bad_loops(grid)):
                c2 = get_cycle_length(i, grid)
                if c2 != 0:
                    if c2 != final_loop_len:
                        impossible_options.add(op)
            grid[i] = '.'

    # undo it just in case
    grid[cell] = '.'

    possible_options = possible_options - impossible_options
    return possible_options

# if only one possible option, fill
def try_solve(cell, grid) -> bool:
    ops = get_possible_options(cell, grid)
    if len(ops) == 1:
        grid[cell] = ops.pop()
        return True
    return False

# cells with at least 2 significant neighbors
def get_knowable(grid) -> set:
    to_solve = set()
    for k, v in grid.items():
        if v != '.':
            continue
        if count_neighbors(k) < 2:
            continue
        to_solve.add(k)
    return to_solve

def get_solvable(knowable: set) -> set:
    solvable = set()
    for i in knowable:
        if len(get_positive_neighbors(i, grid)) >= 2:
            solvable.add(i)
        elif len(get_negative_neighbors(i, grid)) >= 2:
            solvable.add(i)
    return solvable

# solve
def solve_part1(grid):
    while True:
        to_solve = get_knowable(grid)
        # print('tosolve', to_solve)
        n0 = len(to_solve)
        # print(f'to solve has: {n0} items')
        for i in to_solve:
            try_solve(i, grid)
        to_solve = get_knowable(grid)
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
# print_grid(grid)
print('are there bad loops?', are_there_bad_loops(grid))

print(f'part 1: {calculate_time(grid)} microseconds\n\n')

