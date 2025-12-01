
def rot_to_number(starting_number, rotation):
    direction = rotation[0]
    amount = int(rotation[1:].strip())
    count_0 = amount // 100
    amount = amount % 100

    if direction == "L":
        if amount > starting_number and starting_number != 0:
            count_0 += 1
        new_pos = (starting_number - amount) % 100
        if new_pos == 0:
            count_0 += 1
    else:
        if (starting_number + amount) >= 100:
            count_0 += 1
        new_pos = (starting_number + amount) % 100

    return new_pos, count_0

with open("1/input.txt") as f:
    lines = f.readlines()
    f.close()

outputs = []

new_start, zero = rot_to_number(50, lines[0])
outputs.append(new_start)
zeros = zero

for line in lines[1:]:
    new_start, add_to_0count = rot_to_number(new_start, line)
    zeros += add_to_0count
    outputs.append(new_start)

print("zeros: ", zeros)
# print("outputs: ",  outputs)
print(outputs.count(0))

