from itertools import cycle


with open("input.txt", "rt") as f:
    program = iter(f.read().strip())

total = 0
distance = 0
instruction = next(program)
for waypoint in cycle("oygbvr"):
    distance += 1

    if waypoint == instruction:
        total += distance
        distance = 0

        instruction = next(program, None)
        if instruction is None:
            break

        continue

print(total)
