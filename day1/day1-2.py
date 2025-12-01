how_many_times_zero = 0
dial_position = 50

with open('.\day1\input-simple.txt') as fp:
    lines = fp.readlines()

for line in lines:
    direction = line[0]
    amount = int(line[1:])

    if direction == "R":
        new_dial_position = dial_position + amount

    elif direction == "L":
        new_dial_position = dial_position - amount

    dial_position = new_dial_position % 100

    if dial_position == 0:
        how_many_times_zero += 1
    else:
        how_many_times_zero += abs(new_dial_position // 100)

print(how_many_times_zero)