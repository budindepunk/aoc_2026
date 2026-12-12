
def check(n, string):
    for i in range(n):
        j = 0
        c = string[i]

        while i + j * n < len(string):
            if c == '?' and string[i + j * n] != '?':
                c = string[i + j * n]
            if string[i + j * n] != c and string[i + j * n] != '?':
                return False
            j += 1
    return True

superline = ''
lines = []

with open('day4_input', 'r') as f:
    for line in f:
        lines.append(line.strip())
        superline = superline + line.strip('\n')

# part 1: check each line in input
part1 = 0
for line in lines:
    for n in range(1, len(line) + 1):
        if (check(n, line)):
            part1 += n
            break

# part 2: create superline from input and check once
part2 = 0
for n in range(1, len(superline) + 1):
    if (check(n, superline)):
        part2 += n
        break

print('part 1:', part1)
print('part 2:', part2)