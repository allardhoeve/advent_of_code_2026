import re

import pytest

from microwave import Append, Backspace, Octal, Divide, Multiply, Replace, parse_instruction_set, execute_operations


def _get_sample_outcomes():
    with open("sample_outcomes") as fh:
        for line_num, outcome in enumerate(fh):
            expected_value, instructions = outcome.split(": ")
            yield int(expected_value), instructions.strip(), line_num


@pytest.mark.parametrize("expected_value, instructions, line_num", list(_get_sample_outcomes()))
def test_example_chain(expected_value, instructions, line_num):
    operations = parse_instruction_set(instructions)
    assert execute_operations(operations) == expected_value


def test_octal():
    assert Octal("oct").execute(0) == 0
    assert Octal("oct").execute(9) == 11
    assert Octal("oct").execute(42) == 52


def test_backspace():
    assert Backspace("bksp").execute(0) == 0
    assert Backspace("bksp").execute(2) == 0
    assert Backspace("bksp").execute(14) == 1


def test_append():
    assert Append("9").execute(0) == 9
    assert Append("8").execute(0) == 8

    assert Append("8").execute(8) == 88
    assert Append("8").execute(1) == 18

    with pytest.raises(ValueError):
        assert Append("aap")


def test_replace():
    assert Replace("1->9").execute(0) == 0
    assert Replace("1->9").execute(10) == 90
    assert Replace("1->9").execute(31891) == 39899


def test_multiply():
    assert Multiply("*9").execute(0) == 0
    assert Multiply("*2").execute(10) == 20
    assert Multiply("*3").execute(3) == 9


def test_divide():
    assert Divide("/9").execute(0) == 0  # 0 divided by something is 0

    assert Divide("/2").execute(10) == 5
    assert Divide("/2").execute(5) == 2  # round down

    assert Divide("/3").execute(6) == 2
    assert Divide("/3").execute(5) == 1  # round down

    with pytest.raises(ValueError):
        assert Divide("/aap")

    with pytest.raises(ValueError):
        assert Divide("/0").execute(5) == 0