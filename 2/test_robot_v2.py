# content of test_sample.py

from robot import get_distance


# r -> o -> y -> g -> b -> v

def test_distance():
    assert get_distance("r", "r") == 6
    assert get_distance("r", "o") == 1
    assert get_distance("r", "y") == 2
    assert get_distance("r", "g") == 3
    assert get_distance("r", "b") == 4
    assert get_distance("r", "v") == 5

    assert get_distance("y", "b") == 2


def test_distance_loops():
    assert get_distance("v", "r") == 1
    assert get_distance("g", "o") == 4
