from typing import Tuple, Generator
import pytest

from barcode import pattern_matches, get_shortest_pattern
TEST_LIMIT = 10


def get_test_data() -> Generator[Tuple[str, str, int]]:
    with open("input") as i_fh, open("samples") as s_fh:
        for line_num, (_input, sample) in enumerate(zip(i_fh, s_fh), start=1):
            yield _input.strip(), sample.strip(), line_num


@pytest.mark.parametrize("input_line, expected_pattern, line_num", get_test_data())
def test_sample_answers(input_line, expected_pattern, line_num):
        assert pattern_matches(input_line, expected_pattern)


@pytest.mark.parametrize("input_line, expected_pattern, line_num", get_test_data())
def test_find_shortest_pattern(input_line, expected_pattern, line_num):
    assert len(get_shortest_pattern(input_line)) == len(expected_pattern)