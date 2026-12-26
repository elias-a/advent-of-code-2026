from collections import defaultdict


connections = defaultdict(set)
with open("input.txt", "rt") as f:
    for row in f:
        id_, others = row.strip().split("-")

        for other_id in others.split(","):
            connections[id_].add(other_id)
            connections[other_id].add(id_)

while len(connections.keys()) > 1:
    internal = {id_ for id_, others in connections.items() if len(others) == 4}
    updated_connections = defaultdict(set)

    for id_ in internal:
        updated_connections[id_] = {other_id for other_id in connections[id_]
                                    if other_id in internal}

    connections = updated_connections

print(list(connections.keys())[0])
