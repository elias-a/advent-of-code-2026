from collections import defaultdict


def decimal_to_octal(n):
    s_num = str(n % 8)
    i = 1

    while True:
        d = (n // (8 ** i) % 8)

        if 8 ** i >= n:
            break

        s_num = str(d) + s_num
        i += 1

    return int(s_num)


with open("input.txt", "rt") as f:
    buttons = set(f.read().strip().split(" "))

results = {0}
num_to_operations = defaultdict(set)
current_branches = [(0, buttons)]
while len(current_branches) > 0:
    last, operations = current_branches.pop()

    for button in operations:
        number = last

        if "*" in button:
            updated = number * int(button[2:-1])
        elif "/" in button:
            updated = number // int(button[2:-1])
        elif "->" in button:
            sep_index = button.index("->")
            updated = int(str(number).replace(button[1:sep_index], button[sep_index+2:-1]))
        elif "oct" in button:
            updated = decimal_to_octal(number)
        elif "bksp" in button:
            updated = int(str(number)[:-1] or 0)
        else:
            updated = int(str(number) + button[1:-1])

        if updated < 10000:
            number = updated

        results.add(number)

        remaining = buttons - num_to_operations[number]
        if len(remaining) > 0:
            current_branches.append((number, remaining))
            for op in remaining:
                num_to_operations[number].add(op)

print(sum(results))
