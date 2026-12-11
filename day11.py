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

def merge(intervals):
    if len(intervals) == 1:
        return intervals
    intervals = sorted(intervals)
    new_intervals = set()
    removed = set()
    for k in range(len(intervals)):
        for l in range(k + 1, len(intervals)):
            i = intervals[k]
            j = intervals[l]
            if j in removed or i in removed:
                continue
            # i is exactly j -> copy one of them
            if i == j:
                # print('B:', i, j)
                new_intervals.add(i)
                continue
            # i is completely inside j -> copy only j
            if i[0] >= j[0] and i[1] <= j[1]:
                # print('C:', i, j)
                new_intervals.add(j)
                removed.add(i)
                continue
            # j is completely inside i -> copy only i
            if j[0] >= i[0] and j[1] <= i[1]:
                # print('D:', i, j)
                new_intervals.add(i)
                removed.add(j)
                continue
            # i starts before j starts, ends before j ends -> copy from i[0] to j[1]
            if (i[0] < j[0] and i[1] <= j[1]) and i[1] >= j[0]:
                # print('E:', i, j, '->', (i[0], j[1]))
                new_intervals.add((i[0], j[1]))
                removed.update([i, j])
                continue
            # i starts after j start, i ends after j ends -> copy from j[0] to i[1]
            if (i[0] > j[0] and i[1] >= j[1]) and i[1] <= j[0]:
                # print('F:', i, j, '->', (j[0], i[1]))
                new_intervals.add((j[0], i[1]))
                removed.update([i, j])
                continue
            # i starts and ends before j starts -> copy both
            if i[1] < j[0] or j[1] < i[0]:
                # print('A:', i, j)
                new_intervals.add(i)
                new_intervals.add(j)
                continue

            raise Exception()
    new_intervals = new_intervals - removed
    return new_intervals

def merge_forever(intervals):
    n = len(intervals)
    merged = merge(intervals)
    while n != len(merged):
        n = len(merged)
        merged = merge(merged)
    return merged



# process rules - flip
def part2(reversed_instructions, options):
    for i, step in enumerate(reversed_instructions):
        new_ops = set()
        # print(i, len(options), step)
        print(i)
        for start, end in options:
            # apply rule
            if step[3] == '+':
                new_start = start - int(step[4])
                new_end = end - int(step[4])
            if step[3] == '-':
                new_start = int(step[2]) - end + 1
                new_end = int(step[2]) - start + 1
            #print('    ', acc, new)
            if len(step) == 9:
                a = int(step[-1])
                if step[-2] == '<':
                    new_ops.add((new_start, min(new_end, a + 1)))
                    new_ops.add((max(a, start), end))
                if step[-2] == '>':
                    new_ops.add((max(a, new_start), new_end))
                    new_ops.add((start, min(end, a + 1)))
            else:
                new_ops.add((new_start, new_end))
        new_ops = {(a, b) for a, b in new_ops if b > a}
        if len(step) == 9 and len(new_ops) < 10_000:
            #new_ops = merge_forever(new_ops)
            new_ops = new_merge(list(sorted(new_ops)))
        options = new_ops
    return options # intervals, not merged

##################################
###        CHECK THIS         ####
##################################

def compare(i, j):
    # sorted by first coord
    if i == j:
        return 1 # the same exactly -> keep just one
    if i[0] == j[0]:
        if i[1] > j[1]: # i contains j -> keep i
            return 1
        if i[1] < j[1]: # j contains i -> keep j
            return 2
    if i[0] < j[0]:
        if i[1] > j[1]: # i contains j -> keep i
            return 1
        if i[1] >= j[0]: # fuse them -> i[0], j[1]
            return 3
        if i[1] < j[0]: # no overlap -> keep both
            return 0
    # j[0] will never be > i[0] if they are sorted

def new_merge(intervals):
    curr = 0
    while True:
        i = curr
        if (i + 1 > len(intervals) - 1):
            break
        # print('here looking at i =', i)
        # print('comparing', intervals[i], 'and', intervals[i+1])
        # compare each with the next one
        c = compare(intervals[i], intervals[i+1])
        if not c:
            # done.append(intervals[i])
            # they both stay. move on
            curr += 1
        elif c == 1:
            # done.append(intervals[i])
            # skip the next one (j), it was eaten. how to skip it?
            # print('  ->', intervals[i+1], 'is removed')
            intervals.remove(intervals[i+1])
            # curr += 1
        elif c == 2:
            # append nothing, j contains i and i is discarded
            # print('  ->', intervals[i], 'is removed')
            intervals.remove(intervals[i])
            # curr += 1
        elif c == 3:
            # they are fused
            # print('  ->', (intervals[i][0], intervals[i+1][1]), 'is added')
            # print('  ->', intervals[i + 1], 'is removed')
            intervals[i] = (intervals[i][0], intervals[i + 1][1])
            intervals.remove(intervals[i + 1])

            # don't skip anything, check again
    return intervals



reversed_instructions = list(reversed(instructions))

example_correct = {412, 415, 416, 421, 422, 423, 424, 429, 430, 433, 438, 441, 442, 447, 448, 449, 450, 455, 456, 459,
                   460, 463, 464, 469, 470, 471, 472, 477, 478, 481, 486, 489, 490, 495, 496, 497, 498, 503, 504, 507}
options = set()
options.add((2026, 2027))

a = part2(reversed_instructions, options)
print('part 2 nb intervals unmerged ->', len(a)) # intervals, not merged


# print(sorted(a))
merged = new_merge(list(sorted(a)))
# print(merged)
# merged = list(sorted(merge_forever(a)))

# print(merged)
print('part 2 nb intervals after merge ->', len(merged))
print('part 2 ->', sum(bb - aa for aa, bb in merged))


# test = {(1, 2), (3, 7), (6, 8), (7, 8), (10, 12), (11, 15)}
# print('test: amount intervals unmerged:', len(test))
# test_merged = new_merge(list(sorted(test)))
# print('test: amount intervals merged:', len(test_merged))
# print(test_merged)

# with new_merge
# part 2 nb intervals unmerged -> 185048
# part 2 nb intervals after merge -> 185032
# part 2 -> 242697312383376 TOO HIGH


# with merge_forever takes forever and doesnt do it