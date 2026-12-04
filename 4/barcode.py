#!/usr/bin/python3
import re
import sys
from itertools import cycle, product
from typing import List, Generator


# We have patterns like
# b???o
#
# We must find the shortest pattern from red (r), orange (o), yellow (y), green (g), blue (b), and violet (v) that
# repeats until we have the correct length that matches the barcode. ? is a wildcard.
#
# To find the barcode, we must try patterns like "bo" and "bbo" and "bvo" until we have a match.
#
# So we must have routines
# 1. Check a pattern 'orb' against the barcode 'o?b'
# 2. Detect what letters we NEED in the barcode
# 3. Assemble possible patterns that COULD match the barcode

### IDEAS
# - rstrip ? at the end, because they don't matter. Any pattern will match
# - lstrip -> no, this matters. "bov" will not match "??bov". Replace beginning ?? with "ov?"
#             yes, efficient, but only if we do something with begin letters to speed up the pattern
# - The get_letters output should maybe keep letters in order. This may be slightly more efficient


def get_letters(barcode: str) -> set[str]:
    return set(re.sub(r"\?", "", barcode))


def get_sections(barcode: str) -> List[str]:
    return list(filter(None, barcode.split("?")))


def pattern_matches(barcode: str, pattern: str):
    return all(b == "?" or b == p for b, p in zip(barcode, cycle(pattern)))


def get_patterns(barcode: str) -> Generator[str]:
    letters = list(sorted(get_letters(barcode)))

    if not letters:
        yield "r"
        raise StopIteration

    for pattern_length in range(1, len(barcode) + 1):
        print(f"At pattern length {pattern_length}")
        for combo in product(letters, repeat=pattern_length):
            yield "".join(combo)


def get_shortest_pattern(barcode: str) -> str:
    count = 0
    for pattern in get_patterns(barcode):
        count += 1
        if pattern_matches(barcode, pattern):
            return pattern

    raise RuntimeError(f"No matching pattern found for {barcode} in {count} patterns")


if __name__ == "__main__":
    if len(sys.argv) > 1:
        print(get_shortest_pattern(sys.argv[1]))
        sys.exit(0)

    with open("input.long") as fh:
        instruction_count = 0

        for line in fh:
            _barcode = line.strip()
            pattern = get_shortest_pattern(_barcode)

            instruction_count += len(pattern)

            print(f"Barcode: {_barcode} has shortest pattern: {pattern}")

    print(f"--- Total instructions: {instruction_count}")
