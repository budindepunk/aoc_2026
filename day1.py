
one = 0
two = 0
three = 0

all = []

with open('day1_input', 'r') as f:
    for line in f:
        all.append(int(line))

# count instances of i in the list for each i in the list
dict = {i:all.count(i) for i in all}

# now sort by value
dict2 = {k: v for k, v in sorted(dict.items(), key=lambda item: item[1])}
keys_list = list(dict2.keys())

# part1
print('three most:', int(keys_list[-1]) * int(keys_list[-2]) * int(keys_list[-3]))

# part2
print('three least:', int(keys_list[0]) * int(keys_list[1]) * int(keys_list[2]))
