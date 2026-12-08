f = open('day8_input', 'r')
lines = f.readlines()

seed = lines[0].strip().split(' ')[-1]
pass_start = int(lines[1].strip().split(' ')[-1]) - 1 # nth letter is index n-1
pass_len = int(lines[2].strip().split(' ')[-1])


string = seed
step = 1 # cuantas letras quiero copiar
while(len(string) < (pass_start + pass_len)):
    pos = step - 1 # ultima letra que quiero copiar
    new_string = ''
    i = pos
    while i >= 0:
        new_string += string[pos + i]
        i -= 1
    string += new_string
    #print('at step', step, 'len(string) is', len(string))
    step += 1

password = ''
j = 0
while j < pass_len:
    password += string[pass_start + j]
    j += 1

print('password part 1:', password)

# # are lists faster than strings?
# # part 2

