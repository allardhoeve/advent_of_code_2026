#!/usr/bin/env python3
from collections import defaultdict
from typing import NamedTuple, Iterable


class Coordinate(NamedTuple):
    x: int
    y: int

    @classmethod
    def from_string(cls, position: str) -> "Coordinate":
        x, y = position.strip().split(",", 1)
        return cls(int(x), int(y))

    def __str__(self) -> str:
        return f"({self.x}, {self.y})"


INSTRUCTIONS: dict[str, str] = defaultdict()
RESOLVED: dict[str, Coordinate] = dict()


def _strip(chunks: Iterable[str]) -> list[str]:
    return [c.strip() for c in chunks]


def resolve_instruction(code: str, instruction: str) -> Coordinate|None:
    # A is at 10606,13707
    if instruction.startswith("at"):
        _, where = _strip(instruction.split("at", 1))
        position = Coordinate.from_string(where)
        RESOLVED[code] = position
        return RESOLVED[code]

    elif " from " in instruction:
        delta, where = _strip(instruction.split(" from "))

        reference = resolve_coordinate(where)
        (dx, dy) = delta.split(",")
        position = Coordinate(reference.x + int(dx), reference.y + int(dy))
        RESOLVED[code] = position
        return RESOLVED[code]

    # SHOVEL is between F and C
    elif instruction.startswith("between"):
        _, where = _strip(instruction.split("between", 1))
        one, two = _strip(where.split("and", 1))

        # recurse into the referenced coordinates
        pos1 = resolve_coordinate(one)
        pos2 = resolve_coordinate(two)

        position = Coordinate((pos1.x + pos2.x) // 2, (pos1.y + pos2.y) // 2)

        RESOLVED[code] = position
        return RESOLVED[code]

    raise ValueError(f"Invalid instruction '{instruction}'")


def resolve_coordinate(code: str) -> Coordinate | None:
    code = code.strip()

    if code in RESOLVED:
        return RESOLVED[code]

    instruction = INSTRUCTIONS[code]
    return resolve_instruction(code, instruction)




if __name__ == "__main__":
    with open("input") as f:
        for line in f:
            c, i = line.strip().split(" is ", 1)
            INSTRUCTIONS[c] = i

    coordinate = resolve_coordinate("SHOVEL")
    print(f"Shovel coordinate: {coordinate}")

