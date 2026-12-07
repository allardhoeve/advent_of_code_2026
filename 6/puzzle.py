#!/usr/bin/env python3
from collections import defaultdict
from itertools import combinations

# We kunnen het als een puzzel zien. Het blijkt uit counter.py,
# dat alle stukjes 2, 3, of 4 connecties hebben, net als bij het voorbeeld.
#
# Dat is eigenlijk een puzzel:
# 1. Hoekstukkes hebben 2 verbindingen
# 2. Randstukjes hebben 3 verbindingen
# 3. Binnenstukjes hebben er er 4.
#
# Stel je begint zo:
# xxxx   # hier weet je nog niets
# axxx   # zoek gewoon een a stukje uit, maakt niet uit welke en zet die op (1,1)
# abxx   # zoek gewoon een b stukje uit, maakt niet uit welke met 3 connecties en zet die op (1,2)
# abcx   # dan moet je weer een stukkje met 2 of 3 hebben met connectie b, zet op 1,3
# abcd   # nu MOET er wel een stukej met 2 verbindingen komen op 1,4
#
# Stukje:
# class Stukje:
#   verbindingen = List[Stukje]
#   geplaatst = Tuple(int, int)


# 1. Neem de lijst, split die, maak er verbindingsobjecten van

all_connections = defaultdict(list)
laid = set()


# This method finds the next piece in snake-order, so
# >>>>>>>>>>v
# v<<<<<<<<<<
# >>>>>>>>>>v
# etc

def find_next_piece(current_piece):
    # For the piece given, find the next piece that is connected to it in the snake.
    #
    #    1 - 2 - A - #
    #    |   |   |
    #    # - B - #
    #        |
    #        #
    #
    # If we are at 2, we first want to walk along the top-edge.
    # - Of candidates A and B, they are both connected to 1 piece.
    # - But A has 2 unlaid connections, whereas B has 3.
    # - So we choose A.
    #
    #    1 - 2 - 3 - A
    #        |   |   |
    #        # - B - #
    #            |
    #            #
    #
    # Approaching the corner, this logic holds, and we choose A.
    #
    #    1 - 2 - 3 - 4
    #                |
    #                #
    #
    # Then rounding the corner there is only one candidate.
    #
    #    1 - 2 - 3 - 4
    #        |   |   |
    #        # - A - 5
    #            |   |
    #            # - B
    #                |
    #                #
    #
    # So we are at 5, and of candidates A and, both have two unlaid connections. But A has two laid connections,
    # so that is our candidate.

    # So we first filter all candidates that have not been laid
    candidates = [p for p in all_connections[current_piece] if p not in laid]

    if not candidates:
        return None

    # Then we want the one with 1. the most laid connections, 2. the least unlaid connections
    def get_laid_unlaid(piece):
        laid_connections = len([c for c in all_connections[piece] if c in laid])
        unlaid_connections = len([c for c in all_connections[piece] if c not in laid])

        return -laid_connections, unlaid_connections  # negative laid_connections to sort desc

    next_candidate = sorted(candidates, key=get_laid_unlaid)[0]
    return next_candidate


if __name__ == "__main__":
    with open("input1") as fh:
        for line in fh:
            node, connections = line.strip().split("-", 2)

            for connection in connections.split(","):
                all_connections[node].append(connection)
                all_connections[connection].append(node)

    snake = []

    # just start somewhere in a corner, so choose 1
    # the logic works on all rotated versions of the grid, so it doesn't matter
    corner = [piece for piece, connections in all_connections.items() if len(connections) == 2][0]
    laid.add(corner)
    snake.append(corner)

    # then we just go somewhere, it also doesn't matter where we go
    first_piece = all_connections[corner][0]
    laid.add(first_piece)
    snake.append(first_piece)

    sanity = len(all_connections)  # number of pieces
    while (True):
        piece = find_next_piece(snake[-1])

        if not piece:
            break

        laid.add(piece)
        snake.append(piece)

        if sanity < len(laid):
            print(f"I've seen to many pieces {len(laid)} > {sanity}")
            break

    center = snake[len(snake) // 2]
    print(f"Center piece is: {center}")
    print(f"Last piece is: {snake[-1]}")
