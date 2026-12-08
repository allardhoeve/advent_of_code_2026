from neutrino import find_password, read_file


def test_example1():
    seed, start, length = read_file("example1")
    assert find_password(seed, start, length) == "dceacbed"