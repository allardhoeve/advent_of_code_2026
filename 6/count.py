#!/usr/bin/env python
from collections import Counter


counter = Counter()

with open("input1") as fh:
    for line in fh:
        node, connections = line.strip().split("-", 2)
        nodes = connections.split(",")

        counter[node] += len(nodes)
        counter.update(nodes)

print(counter.most_common(4))
