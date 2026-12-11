instructions = []

with open('day11_input', 'r') as f:
    for line in f:
        instructions.append(line.strip().split(' '))

acc = 2026
def part1(acc, instructions):
    for step in instructions:
        if len(step) == 9:
            # there is condition
            if step[-2] == '<':
                if acc >= int(step[-1]):
                    continue
            if step[-2] == '>':
                if acc <= int(step[-1]):
                    continue
        # apply rule
        if step[3] == '+':
            acc += int(step[4])
        if step[3] == '-':
            acc = int(step[2]) - acc
    return acc

print('part1', part1(acc, instructions))

# part 2
reversed_instructions = list(reversed(instructions))

options = set()
options.add(2026)

# process rules - flip
print(len(reversed_instructions))
for i, step in enumerate(reversed_instructions):
    #print(step)
    new_ops = []
    #print(options, step)
    # print(i, len(options))
    for acc in options:
        #acc = options.pop()
        # apply rule
        new = acc
        if step[3] == '+':
            new -= int(step[4])
        if step[3] == '-':
            new = int(step[2]) - acc
        #print('    ', acc, new)
        if len(step) == 9:
            #print('found a condition')
            if step[-2] == '<':
                if new < int(step[-1]):
                    #print(f'{new} is smaller than {int(step[-1])}. appending {new}')
                    new_ops.append(new)
                if acc >= int(step[-1]):
                    new_ops.append(acc)
            if step[-2] == '>':
                if new > int(step[-1]):
                    #print(f'{new} is smaller than {int(step[-1])}. appending {new}')
                    new_ops.append(new)
                if acc <= int(step[-1]):
                    new_ops.append(acc)
        else:
            new_ops.append(new)
    new_ops = set(new_ops)
    #print('  ->', new_ops, {x: part1(x, instructions[instructions.index(step):]) for x in new_ops})
    #print()
    options = new_ops
    #print(options)

print('part2', len(options))
print(options)

example_correct = {412, 415, 416, 421, 422, 423, 424, 429, 430, 433, 438, 441, 442, 447, 448, 449, 450, 455, 456, 459,
                   460, 463, 464, 469, 470, 471, 472, 477, 478, 481, 486, 489, 490, 495, 496, 497, 498, 503, 504, 507}

print(example_correct == options)
#for i in options:
#    print(i, ':', part1(i, instructions))
# keep = set()
# for i in options:
#     if part1(i) == 2026:
#         keep.add(i)
#
# print(len(keep))
