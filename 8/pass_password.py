#!/usr/bin/env python3
from neutrino import find_password, read_file, iterations_needed
import sys


if __name__ == '__main__':
    filename = sys.argv[1] if len(sys.argv) > 1 else "example1"
    seed, start, length = read_file(filename)

    rounds = iterations_needed(start, length)
    print(f"We'll need {rounds} rounds of calculations")
    print(find_password(seed, start, length))