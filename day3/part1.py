from itertools import combinations


trees = []
with open("input.txt", "rt") as f:
    for row in f:
        trees.append([j for j, pos in enumerate(row) if pos == "#"])

num_squares = 0
pairs = [list(combinations(trees_in_row, 2)) for trees_in_row in trees]
for i, pairs_in_row in enumerate(pairs[:-1]):
    for pair in pairs_in_row:
        bottom = (pair[1] - pair[0]) + i
        if bottom < len(pairs) and pair in pairs[bottom]:
            num_squares += 1

print(num_squares)
