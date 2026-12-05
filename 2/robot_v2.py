#!/usr/bin/env python3

import sys
from collections import Counter


waypoints = {"r": 1,
             "o": 2,
             "y": 3,
             "g": 4,
             "b": 5,
             "v": 6}


def get_distance(a: str, b: str) -> int:
    try:
        origin = waypoints[a]
        destination = waypoints[b]
    except KeyError as e:
        sys.stderr.write(f"Wrong waypoint {a} or {b} in input, waypoints are from 'roygbv'.\n")
        sys.exit(1)

    distance = destination - origin
    return distance if distance > 0 else distance + 6


def run_course(course: str):
    current_waypoint = "r"
    distance_traveled = 0

    for instruction in course:
        # fetch where we are headed, then measure the distance to there
        distance = get_distance(current_waypoint, instruction)
        distance_traveled += distance

        # print(f"Found instruction {instruction}, distance is {distance}, total distance traveled is {distance_traveled}")

        # now set the course and current waypoint
        current_waypoint = instruction

    print(f"Reached end of course. Total distance traveled: {distance_traveled}")


if __name__ == "__main__":
    with open("input") as fh:
        course = fh.read().strip()

    instruction_counter = Counter(course)
   
    # Counter({'v': 278, 'b': 251, 'o': 178, 'r': 157, 'g': 112})
    # Input only has some letters, no y, so let's disregard that one
    # r -> v -> b -> g -> o 

    new_course = ""

    for character in ("r", "v", "b", "g", "o"):
        new_course += character * instruction_counter[character]

    run_course(course)
    run_course(new_course)
