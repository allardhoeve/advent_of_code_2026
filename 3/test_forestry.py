
from forestry import Grid


def _form_grid(filename: str) -> (Grid, int):
    with open(filename) as fh:
        expected_count = int(fh.readline().strip())
        grid = Grid(fh.readlines())

    return grid, expected_count


def test_grid_size():
    grid, squares = _form_grid("samples/1")

    assert grid.size == 5
    assert squares == 1


def test_get_all_trees():
    grid, squares = _form_grid("samples/1")

    assert grid.get_all_trees() == [(0, 0), (0, 4), (4, 0), (4, 4)]


def test_sample_1():
    grid, squares = _form_grid("samples/1")

    assert grid.count_squares() == squares


def test_sample_2():
    grid, squares = _form_grid("samples/2")

    assert grid.count_squares() == squares


def test_sample_3():
    grid, squares = _form_grid("samples/3")

    assert grid.count_squares() == squares


def test_sample_4():
    grid, squares = _form_grid("samples/4")

    assert grid.count_squares() == squares


def test_sample_5():
    grid, squares = _form_grid("samples/5")

    assert grid.count_squares() == squares


def test_sample_6():
    grid, squares = _form_grid("samples/6")

    assert grid.count_squares() == squares



