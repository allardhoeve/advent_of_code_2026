#!/usr/bin/env python3
from dataclasses import dataclass, InitVar
from itertools import combinations
from typing import NamedTuple


class Tree(NamedTuple):
    row: int
    column: int


@dataclass
class Grid:
    text_grid: InitVar(str)
    grid: List[List[bool]] | None = None
    size: Tuple[int, int] | None = None

    def __post_init__(self, text_grid):
        grid = [line.strip() for line in text_grid]

        if not all(len(line) == len(grid) for line in grid):
            raise ValueError("Input grid is not square, or even")

        self.grid = grid
        self.size = len(self.grid)


    def get_all_trees(self) -> Set[Tree]:
        return {Tree(row, col) for row in range(self.size) for col in range(self.size) if self.grid[row][col] == "#"}


    def count_squares(self) -> int:
        count = 0

        # for each line, see if we have trees
        # - if we find a tree, see if there is a tree further ahead in the row
        # - if we find another tree in the row, we also need a tree the same distance down, and also one the same distance ahead and down (so horizontal, vertical and diagonal, same distance)
        for x in range(self.size):
            # detect tree tuples in this lines by their coordinates
            tree_indices = [i for i, x in enumerate(self.grid[x]) if x == "#"]
            tree_pairs = combinations(tree_indices, 2)

            for (left_index, right_index) in tree_pairs:
                distance = right_index - left_index

                print(f"Row {x}, pair found at {left_index}, {right_index} with distance {distance}")

                try:
                    # look "distance" rows down and see if there is a tree "distance" rows down from our first tree
                    if self.grid[x + distance][left_index] != "#":
                        # nope, we continue
                        print(f" - Not a square, because there is no tree in {x + distance}, {left_index}");
                        continue

                    if self.grid[x + distance][right_index] != "#":
                        # nope, we continue
                        print(f" - Not a square, because there is no tree in {x + distance}, {right_index}");
                        continue

                    print(f" - This is a square!")
                    count += 1

                except IndexError:
                    print(f" - Not a square, because there are not enough rows of trees below")

        return count


    def count_squares_rotated(self) -> int:
        squares = set()

        # So we get a set of combinations of all trees with get_all_trees(). These are ALL the tree combos in this input file.
        # These are all doubled, because the algo will find two hits on samples/1
        # So we'll filter these out later by sorting the points and adding them to a set

        # Say we have four points, A, B, C, D
        # Out combination will give us A and B, we will find C and D

        # Distance is now a tuple of row and column distance, which can be negative

        trees = self.get_all_trees()
        count = 0

        for (a, b) in combinations(trees, 2):
            row_distance = b.row - a.row 
            col_distance = b.column - a.column

            # Now we find two more points at various places, observe:
            #   .A...
            #   ....B
            #   .....
            #   C....
            #   ...D.
            #
            # This has its first tuples A (0,1) and B (1,4), which is row_distance of 1 and col_distance of 3.
            # - We'll find the third point C in (0, 3), which is row_distance of 3 and col_distance of -1 from A, so reversed and negative
            # - We'll find the fourth point D in (3, 4), which is row_distance of 3 and col_distance of -1 from B, so reversed and negative

            c = (a.row + col_distance, a.column - row_distance)
            d = (b.row + col_distance, b.column - row_distance)

            if c in trees and d in trees:
                square = tuple(sorted((a, b, c, d)))

                if square in squares:
                    print(f"Found duplicate square for {a} and {b}: {square}")
                else:
                    print(f"Found square for {a} and {b}: {square}")
                    squares.add(square)

        return len(squares)


if __name__ == "__main__":
    with open("input") as file:
        text_grid = file.readlines()

    if text_grid[0].strip().isdigit():
        text_grid.pop(0)

    grid = Grid(text_grid=text_grid)
    print(grid.count_squares_rotated())
