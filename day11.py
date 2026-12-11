instructions = []

with open('day11_input', 'r') as f:
    for line in f:
        instructions.append(line.strip().split(' '))

acc = 2026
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

print(acc)

