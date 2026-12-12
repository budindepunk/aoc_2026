# part 1

left_sides = set()
all_coords = {}
with open('day7_input', 'r') as f:
    for line in f:
        line = line.split()
        left_sides.add(line[0])
        all_coords[line[0]] = line[1:]

solved = set()
solved_coords = {}
def resolve(id) -> tuple:
    if all_coords[id][1] == 'at':
        c = tuple(all_coords[id][-1].split(','))
        # add the coords to the dictionary and the id to the solved set
        solved_coords[id] = (int(c[0]), int(c[1]))
        solved.add(id)
        return c

    if all_coords[id][-2] == 'from':
        other = all_coords[id][-1]
        # resolve the other first if necessary
        if other not in solved:
            resolve(other)
        # then add
        diff = all_coords[id][-3].split(',')
        c = (solved_coords[other][0] + int(diff[0]), solved_coords[other][1] + int(diff[1]))
        # save result and add to set
        solved_coords[id] = c
        solved.add(id)
        return c

    if all_coords[id][1] == 'between':
        other1 = all_coords[id][-1]
        other2 = all_coords[id][-3]
        if other1 not in solved:
            resolve(other1)
        if other2 not in solved:
            resolve(other2)
        # find middle point
        c = ((solved_coords[other1][0] + solved_coords[other2][0]) // 2, (solved_coords[other1][1] + solved_coords[other2][1]) // 2)
        # save result and add to set
        solved_coords[id] = c
        solved.add(id)
        return c

print('part 1 (find SHOVEL):', resolve('SHOVEL'))