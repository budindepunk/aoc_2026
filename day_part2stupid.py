f = open('day8_input', 'r')
lines = f.readlines()

seed = lines[0].strip().split(' ')[-1]
pass_start = int(lines[1].strip().split(' ')[-1]) - 1 # nth letter is index n-1
pass_len = int(lines[2].strip().split(' ')[-1])


pass_start += 100000000000000
desired_len = pass_start + pass_len + 1
print('desired len', desired_len)

import math

# a and b are always 1 in my case now
def special_bhaskara(desired_len):
    c = -((desired_len - len(seed)) * 2)
    result1 = (- 1 + math.sqrt((1) - 4 * c)) / 2
    result2 = (- 1 - math.sqrt((1) - 4 * c)) / 2
    # print(result1, result2)
    if result1 > 0:
        return round(result1)
    if result2 > 0:
        return round(result2)


# how many steps will it take me to get to the length i need?
print('required steps', special_bhaskara(desired_len))

# i know that in step 8, i copy 8 characters from index 7 on.
# so i can take that number i got and never store more chars than ill need

copy_from = seed
step = 1 # cuantas letras quiero copiar

total_steps = special_bhaskara(desired_len)
discarded = 0
copied_last_step = ''
copied = ''
full_string_len = len(seed)
while(step <= total_steps):
    print('step', step)
    # pos = step - 1 # ultima letra que quiero copiar
    copy = step - 1 # primera que quiero copiar
    new_string = ''
    while copy >= 0:
        new_string += copy_from[copy]
        copy -= 1
    #print(new_string)
    # to remaining add new_string
    copy_from = copy_from[1:] + new_string
    copied = copied_last_step + new_string
    #print('copied:::', copied)
    full_string_len += step
    copied_last_step = new_string
    #print('at step', step, 'len(string) is', len(string))
    # dont make this bigger than it needs to be?
    if len(copy_from) > 2 * desired_len:
        copy_from = copy_from[0:2*desired_len]
    step += 1

# print('full_string_len', full_string_len)
# print('copy_first_index', full_string_len - len(copied))
# print('copied:', copied)
copy_first_index = full_string_len - len(copied)
copied_len = len(copied)



password = ''
j = 0
pass_end = pass_start + pass_len
while j < pass_len:
    password += copied[pass_start - copy_first_index + j]
    j += 1

print('password part 2:', password)