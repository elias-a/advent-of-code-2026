with open("input.txt", "rt") as f:
    program = f.read().strip()

preferred = {
    "r": "rvbgyo",
    "o": "orvbgy",
    "y": "yorvbg",
    "g": "gyorvb",
    "b": "bgyorv",
    "v": "vbgyor",
}

distance = 0
remaining_instructions = list(program)
current_waypoint = "r"
while len(remaining_instructions) > 0:
    i, next_waypoint = next(
        (i, w) for i, w in enumerate(preferred[current_waypoint])
        if w in remaining_instructions
    )
    distance += 6 - i
    remaining_instructions.remove(next_waypoint)
    current_waypoint = next_waypoint

print(distance)
