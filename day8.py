f = open('day8_input', 'r')
lines = f.readlines()

seed = lines[0].strip().split(' ')[-1]
pass_start = int(lines[1].strip().split(' ')[-1]) - 1 # nth letter is index n-1
pass_len = int(lines[2].strip().split(' ')[-1])

# part 1

string = seed
step = 1 # cuántas letras quiero copiar
while(len(string) < (pass_start + pass_len)):
    pos = step - 1 # última letra que quiero copiar
    i = pos
    while i >= 0:
        # reference for part 2:
        # print(f'step {step} part {step - i}: at string[{len(string)}] add {string[pos+i]} from [{pos+i}: {pos} + {i}]')
        string += string[pos + i]
        i -= 1
    step += 1

password = ''
j = 0
while j < pass_len:
    password += string[pass_start + j]
    j += 1

print('password part 1:', password)

# part 2

import math

# how many steps would it take to get to desired length or more
# this is a butchered and ad hoc version of quadratic formula
def get_req_steps(desired_len):
    c = -((desired_len - len(seed)) * 2)
    result1 = (- 1 + math.sqrt((1) - 4 * c)) / 2
    result2 = (- 1 - math.sqrt((1) - 4 * c)) / 2
    # it's always result1, but just in case
    if result1 > 0:
        return math.ceil(result1)
    if result2 > 0:
        return math.ceil(result2)
    return 0

# from what index did we copy the letter at desired index,
# and from what index did we copy that one,
# recursively until we find an index from seed
def get_next_index(index):
    if int(index) <= len(seed) - 1:
        return int(index)
    req_steps = get_req_steps(index + 1)
    # Gauss thing: at step N, i add (n (n + 1))/2 chars to the string
    len_string_at_step = ((req_steps - 1) * ((req_steps - 1) + 1)) / 2 + len(seed)
    diff = index - len_string_at_step
    get_it_from = (req_steps - 1) * 2 - diff
    return get_next_index(get_it_from)


pass_start += 100000000000000
index = pass_start

password = ''
i = 0
while i < pass_len:
    letter = string[get_next_index(index + i)]
    password += letter
    i += 1

print('password part 2:', password)
