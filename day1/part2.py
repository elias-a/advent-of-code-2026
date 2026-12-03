from collections import Counter
from itertools import accumulate
from operator import imul


with open("input.txt", "rt") as f:
    counter = Counter(id_ for id_ in f)

result = list(
    accumulate(
        [int(id_) for id_, _ in counter.most_common()][-3:],
        func=imul,
    )
)[-1]
print(result)
