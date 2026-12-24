from itertools import zip_longest


def fix(chunk, pattern):
    fixed = ""
    for p_color, c_color in zip_longest(pattern, chunk):
        if c_color is None:
            fixed += p_color
            continue

        if p_color == "?":
            fixed += c_color
        elif c_color == "?":
            fixed += p_color
        elif p_color == c_color:
            fixed += p_color
        else:
            raise Exception()

    return fixed


def matches(barcode, pattern):
    chunk = barcode[len(pattern):len(pattern)*2]
    remaining = barcode[len(pattern)*2:]

    while len(chunk) > 0:
        pattern = fix(chunk, pattern)

        chunk = remaining[:len(pattern)]
        remaining = remaining[len(pattern):]

    return pattern


with open("input.txt", "rt") as f:
    barcode = "".join([row.strip() for row in f])

pattern = ""
for color in barcode:
    pattern += color

    try:
        pattern = matches(barcode, pattern)

        num_instructions = len(pattern)
        print(num_instructions)

        break
    except Exception:
        continue
