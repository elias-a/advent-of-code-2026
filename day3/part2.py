from collections import defaultdict
from itertools import combinations


trees = []
with open("input.txt", "rt") as f:
    for i, row in enumerate(f):
        trees.extend([(i, j) for j, pos in enumerate(row) if pos == "#"])

diffs_to_trees = defaultdict(set)
num_squares = 0
for tree1, tree2 in combinations(trees, 2):
    row_diff = tree2[0] - tree1[0]
    col_diff = tree2[1] - tree1[1]

    for tree3, tree4 in diffs_to_trees[row_diff, col_diff]:
        if (
            tree1 not in (tree3, tree4) and
            tree2 not in (tree3, tree4) and
            tree3[0] - tree1[0] == col_diff and
            tree1[1] - tree3[1] == row_diff and
            tree4[0] - tree2[0] == col_diff and
            tree2[1] - tree4[1] == row_diff
        ):
            num_squares += 1

    diffs_to_trees[row_diff, col_diff].add((tree1, tree2))

print(num_squares)
