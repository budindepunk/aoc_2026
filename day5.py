buttons = []
with open('day5_input', 'r') as f:
    for line in f:
        buttons = line.strip().split(' ')
# print(buttons)

# create functions for each button
def machine_creator(button):
    if button[1] == '*':
        arg = int(button[2])
        def machine(display):
            return display * arg
        return machine
    if button[1] == '/':
        arg = int(button[2])
        def machine(display):
            return display // arg
        return machine
    if button[2] == '-':
        find = button[1]
        replace = button[4]
        def machine(display):
            display_str = str(display)
            display_str = display_str.replace(find, replace)
            return int(display_str)
        return machine
    if button[1] == 'o':
        def machine(display):
            octal = oct(display)
            octal = octal[2:]
            return int(octal)
        return machine
    if button[1] == 'b':
        def machine(display):
            return display // 10
        return machine
    if len(button) == 3:
        arg = int(button[1])
        def machine(display):
            return display * 10 + arg
        return machine

# example
# buttons = ['[9]', '[*9]', '[/2]', '[1->9]', '[oct]', '[bksp]']

# store the functions for each button in a dictionary
microwave = {}
for button in buttons:
    machine = machine_creator(button)
    microwave[button] = machine

# select combinations of three buttons and press them
numbers = set()
for i in range(len(buttons)):
    first = buttons[i]
    for j in range(len(buttons)):
        second = buttons[j]
        for k in range(len(buttons)):
            third = buttons[k]
            selection = [first, second, third]

            # press buttons
            display = 0
            for b in selection:
                display = microwave[b](display)
            numbers.add(display)

#print('unique results: ', numbers)
print('part 1:', sum(numbers))

# part 2
seen = set()
queue = set([0])
while len(queue) > 0:
    curr = queue.pop()
    for b in buttons:
        new = microwave[b](curr)
        if new in seen or new >= 10_000:
            continue
        seen.add(new)
        queue.add(new)

print('part 2:', sum(seen))