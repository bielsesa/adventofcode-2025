how_many_times_zero = 0
dial_position = 50

with open('input.txt') as fp:
    lines = fp.readlines()

for line in lines:
    direction = line[0]
    amount = int(line[1:])

    if direction == "R":
        dial_position = (dial_position + amount) % 100

    elif direction == "L":
        dial_position = (dial_position - amount) % 100

    if dial_position == 0:
        how_many_times_zero += 1

print(how_many_times_zero)
