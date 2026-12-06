from collections import defaultdict

# create a dictionary with all light IDs and their full list of connections
instructions = defaultdict(set)
with open('day6_input', 'r') as f:
    for line in f:
        key = line.split('-')[0]
        values = line.split('-')[1].strip().split(',')
        instructions[key].update(values)
        for v in values:
            instructions[v].add(key)

# find corners: they have only 2 connections
corners = []
for k, v in instructions.items():
    if len(v) == 2:
        corners.append(k)
print('corners:', corners)

# find length of square: go from corner to corner, only by edges
distance = 0
pos = corners[0]
next_steps = [pos]
been = set()
edge = [] # save an edge for later
while True:
    pos = next_steps.pop()
    been.add(pos)
    edge.append(pos)
    distance += 1
    if pos in corners and pos != corners[0]:
        break
    for step in sorted(instructions[pos]):
        if len(instructions[step]) < 4 and step not in been:
            next_steps.append(step)

distance -= 1
print('distance to corners and center:', distance)
print('edge:', edge)
# find the center: travel diagonally from two corners
# start from a corner -> look at both possible steps
# find what steps those two steps have in common (just one)
# go there -> look at all possible steps from there
# rule out the ones i've already looked at. leaves 2
# find what step those 2 have in common, etc.
def travel_diagonal(corner):
    diagonal_points = [corner]
    seen = set()
    while True:
        pos = diagonal_points[-1]
        seen.add(pos)
        if pos in corners and pos != corner:
            break
        possibilities = []
        for step in instructions[pos]:
            if step in seen:
                continue
            for p in instructions[step]:
                if p not in seen:
                    possibilities.append(p)
        repeated = [p for p in possibilities if possibilities.count(p) > 1]
        diagonal_points.append(repeated[0])
        seen.update(instructions[pos])

    return diagonal_points

diagonal = travel_diagonal(corners[0])
print('center:', diagonal[len(diagonal)//2])


# part 2
# assign coordinates to each light in a dictionary

coords = {}
for i, point in enumerate(edge):
    coords[point] = (i, 0)
seen = set()
seen.update(edge)

while True:
    next_edge = []
    for point in edge:
        point_coord = coords[point]
        for next_point in instructions[point]:
            if next_point not in seen:
                coords[next_point] = (point_coord[0], point_coord[1] + 1)
                seen.add(next_point)
                next_edge.append(next_point)
    if len(next_edge) == 0:
        break
    edge = next_edge

# rotate 90deg clockwise
def rotate(coords):
    new_coords = {}
    for k, v in coords.items():
        new_coords[k] = (v[1], -v[0])
    return new_coords

def flip_x(coords):
    new_coords = {}
    for k, v in coords.items():
        new_coords[k] = (-v[0], v[1])
    return new_coords

def flip_y(coords):
    new_coords = {}
    for k, v in coords.items():
        new_coords[k] = (v[0], -v[1])
    return new_coords

def translate(coords, howmuch: tuple):
    new_coords = {}
    for k, v in coords.items():
        new_coords[k] = (v[0] + howmuch[0], v[1] + howmuch[1])
    return new_coords

def diff_tuples(one, two):
    new = (one[0] - two[0], one[1] - two[1])
    return new

original_coords = coords

# make ID 1 be 0,0
coords = translate(coords, (-coords['1'][0], -coords['1'][1]))

# transform the grid to match the vectors that point between lights 1, 2, 3
coords = rotate(coords)
coords = flip_x(coords)

# move to correct location
coords = translate(coords, (47, 30))

print('\ngoal diff ID1 ID2', diff_tuples((47, 30), (29, 59)))
print('actual diff ID1 ID2', diff_tuples(coords['1'], coords['2']))

print('\ngoal diff ID2 ID3', diff_tuples((29, 59), (56, 35)))
print('actual diff ID2 ID3', diff_tuples(coords['2'], coords['3']))

print('\ngoal diff ID3 ID1', diff_tuples((56, 35), (47, 30)))
print('actual ID3 ID1', diff_tuples(coords['3'], coords['1']))

# find the coordinates we need
print('\n\nlight 2026:', coords['2026'])


# The light with ID 1 goes at coordinates 47,30.
# The light with ID 2 goes at coordinates 29,59.
# The light with ID 3 goes at coordinates 56,35.