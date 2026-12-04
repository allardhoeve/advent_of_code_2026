#!/usr/bin/python3

# We have patterns like
# b???o
#
# We must find the shortest pattern from red (r), orange (o), yellow (y), green (g), blue (b), and violet (v) that
# repeats until we have the correct length that matches the barcode template. ? is a wildcard.
#
# To find the barcode, we must try patterns like "bo" and "bbo" and "bvo" until we have a match
#
# So we must have routines
# 1. Check a pattern against the template
# 2. Detect what letters we NEED in the template
# 3. Assemble possible patterns that COULD match the template

def has_letters(template: str) -> set[str]:
    letters = set(re.sub(r"[^roygbv]", "", template))


def pattern_matches(template: str, pattern: str):
    

