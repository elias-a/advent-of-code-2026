from itertools import chain, permutations


def make_ones(buttons):
    for button in buttons:
        yield [button]


def make_twos(buttons):
    for button in buttons:
        for perm in permutations([button] + buttons, r=2):
            yield perm


def make_threes(buttons):
    for button in buttons:
        for perm in permutations([button, button] + buttons, r=3):
            yield perm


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
    buttons = f.read().strip().split(" ")

one_push = make_ones(buttons)
two_pushes = make_twos(buttons)
three_pushes = make_threes(buttons)

results = set()
for pushes in chain(one_push, two_pushes, three_pushes):
    number = 0

    for push in pushes:
        if "*" in push:
            number *= int(push[2:-1])
        elif "/" in push:
            number //= int(push[2:-1])
        elif "->" in push:
            sep_index = push.index("->")
            number = int(str(number).replace(push[1:sep_index], push[sep_index+2:-1]))
        elif "oct" in push:
            number = decimal_to_octal(number)
        elif "bksp" in push:
            number = int(str(number)[:-1] or 0)
        else:
            number = int(str(number) + push[1:-1])

    results.add(number)

print(sum(results))
