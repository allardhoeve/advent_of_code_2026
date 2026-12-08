from math import isqrt


def read_file(filename):
    with open(filename) as f:
        _, seed = f.readline().strip().split(": ")
        _, start = f.readline().strip().split(": ")
        _, length = f.readline().strip().split(": ")

        return seed.strip(), int(start.strip()), int(length.strip())


def iterations_needed(start, length) -> int:
    return (isqrt(8*(start + length) + 1) - 1) // 2 + 1


def find_password(seed, start, length) -> str:
    pattern = seed

    # password is "length" long
    # password is at position "start"
    copy_length = 1
    position = 0
    while True:
        to_copy = pattern[position:position + copy_length][::-1]  # [::-1] reverses a string. Not all unicode, but enough

        pattern += to_copy  # copy the reversed version to the end
        position += 1       # move one over
        copy_length += 1    # we copy one more character next step

        if len(pattern) >= start + length - 1:
            return pattern[start - 1:start + length - 1]
