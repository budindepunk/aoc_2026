map = [] # list of strings

with open('day3_input', 'r') as f:
    for line in f:
        if line.endswith('\n'):
            map.append(line.strip('\n'))
        else:
            map.append(line)

width = len(map[0])
height = len(map)

# part 1: find squares
count = 0
for row in range(height - 1):  # rows
    for col in range(width - 1):  # columns
        # if i find a #
        if map[row][col] == '#':  # for each #
            side = 0
            for col2 in range(col + 1, width):  # find next # in row
                side += 1
                if map[row][col2] == '#':
                    # check i wouldnt go too far
                    if row + side >= height or col + side >= width:
                        break
                    if (map[row + side][col] == '#' and map[row + side][col + side] == '#'):
                        count += 1
print('part 1:', count)

# part 2: find squares + rotated squares
corner1 = ()
corner2 = ()
count = 0
for row in range(height):
    for col in range(width):
        if map[row][col] == '#':
            corner1 = (row, col)
            for row2 in range(row, height):
                for col2 in range(col + 1, width):
                    if map[row2][col2] == '#':
                        corner2 = (row2, col2)
                        if corner1 == corner2:
                            break
                        delta_row = row2 - corner1[0]
                        delta_col = col2 - corner1[1]

                        if corner1[0] + delta_col >= height or corner1[1] - delta_row >= width:
                            break
                        if row2 + delta_col >= height or col2 - delta_row >= width:
                            break
                        if corner1[1] - delta_row < 0:
                            break
                        if map[corner1[0] + delta_col][corner1[1] - delta_row] == '#' and map[row2 + delta_col][col2 - delta_row] == '#':
                            count += 1
                            continue

print('part 2:', count)