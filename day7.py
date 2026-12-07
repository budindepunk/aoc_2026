# part 1

left_sides = set()
all_coords = {}
doubles = {}
with open('day7_input', 'r') as f:
    for line in f:
        line = line.split()
        if line[0] in left_sides:
            doubles[line[0]] = line[1:]
        else:
            left_sides.add(line[0])
            all_coords[line[0]] = line[1:]

print('all_coords:', len(all_coords))
print('doubles:', len(doubles))
# import collections
# print([item for item, count in collections.Counter(left_sides).items() if count > 1])
#print(all_coords)

# go through the entire list and create instructions for those that don't have them

extra_coords = {}
for k, instruction in all_coords.items():
    # if "at", no prob
    if instruction[1] == 'at':
        continue
    # if "from" and second item not in left_side, create
    if instruction[-2] == 'from' and instruction[-1] not in left_sides:
        neg_diff = ''
        for char in instruction[-3]:
            if char == '-':
                neg_diff = neg_diff + '+'
            elif char == '+':
                neg_diff = neg_diff + '-'
            else:
                neg_diff = neg_diff + char
        # new entry with neg diff and switched places
        extra_coords[instruction[-1]] = ['is', neg_diff, 'from', k]
        left_sides.add(instruction[-1])

    # if "between":
    if instruction[1] == 'between':
        # if second item not in left_side, create:
        if instruction[-3] not in left_sides:
            extra_coords[instruction[-3]] = ['is', 'twice', k, 'minus', instruction[-1]]
            left_sides.add(instruction[-3])
        # if third item not in left_side, create:
        if instruction[-1] not in left_sides:
            extra_coords[instruction[-1]] = ['is', 'twice', k, 'minus', instruction[-3]]
            left_sides.add(instruction[-1])


# all_coords: originally in the input
# doubles: repeated in the input
# extra_coords: created by me

solved = set()
solved_coords = {}
def resolve(id):
    if all_coords[id][1] == 'at':
        c = tuple(all_coords[id][-1].split(','))
        # add the coords to the dictionary and the id to the solved set
        solved_coords[id] = (int(c[0]), int(c[1]))
        solved.add(id)
        #return c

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
        #return c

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
        #return c

    # new instruction for part2
    # A is twice B minus C
    if all_coords[id][1] == 'twice':
        other1 = all_coords[id][-3]
        other2 = all_coords[id][-1]
        if other1 not in solved:
            resolve(other1)
        if other2 not in solved:
            resolve(other2)
        # 2*other1 - other2
        c = ((2 * solved_coords[other1][0]) - solved_coords[other2][0], (2 * solved_coords[other1][1]) - solved_coords[other2][1])
        # save result and add to set
        solved_coords[id] = c
        solved.add(id)
        #return c

# for i in left_sides:
#     resolve(i)
# print(solved_coords['SHOVEL'])

resolve('SHOVEL')
print(solved_coords['SHOVEL'])

# all_coords: originally in the input
# doubles: repeated in the input
# extra_coords: created by me

