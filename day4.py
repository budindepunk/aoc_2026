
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
with open('day4_input', 'r') as f:
    for line in f:
        superline = superline + line.strip('\n')

# part 1: do this for each line in input
# part 2: create superline from input and do it once
total = 0
for n in range(1, len(superline) + 1):
    if (check(n, superline)):
        total += n
        break

print(total)