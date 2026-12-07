#!/usr/bin/env python3
import math
import numpy as np
import networkx as nx
from networkx.algorithms import isomorphism


if __name__ == "__main__":
    edges = []

    with open("input1") as fh:
        for line in fh:
            node, rest = line.strip().split("-", 2)

            for neighbour in rest.split(","):
               edges.append((int(node), int(neighbour)))

    graph = nx.Graph()
    graph.add_edges_from(edges)

    print("The center of the grid is " + str(nx.center(graph)[0]))

    size = math.isqrt(graph.number_of_nodes())

    gm = isomorphism.GraphMatcher(graph, nx.grid_2d_graph(size, size))
    gm.is_isomorphic()

    grid = np.zeros((size, size), dtype=int)

    for node, (r, c) in gm.mapping.items():
        grid[r][c] = node

    # The light with ID 1 goes at coordinates 47, 30.
    # The light with ID 2 goes at coordinates 29, 59.
    # The light with ID 3 goes at coordinates 56, 35.
    wanted_delta_12 = (-18, 29)
    wanted_delta_13 = (9, 5)

    orientations = [np.rot90(grid, k) for k in range(4)] + [np.rot90(np.fliplr(grid), k) for k in range(4)]

    def delta(a, b):
        return (b[0] - a[0]), (b[1] - a[1])

    for orientation in orientations:
        pos = {int(node): (c, r) for (r, c), node in np.ndenumerate(orientation)}

        pos1 = pos[1]
        pos2 = pos[2]
        pos3 = pos[3]
        pos2026 = pos[2026]

        if (delta(pos1, pos2) == wanted_delta_12 and
            delta(pos1, pos3) == wanted_delta_13):

            delta_2026 = delta(pos1, pos2026)
            position_2026 = 47 + delta_2026[0], 30 + delta_2026[1]  # offset from
            print(f"Position of 2026 is in {position_2026[0]},{position_2026[1]}")
            break



