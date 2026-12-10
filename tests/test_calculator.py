""" Calculator Pytest """

import pytest
import math
from calculator import add, mul, sub, div, sin, racineCarree


def test_add():
    """ add integers validation """
    assert add(2, 3) == 5
    assert add(-1, 1) == 0


def test_sub():
    """ sub integers validation """
    assert sub(5, 3) == 2
    assert sub(0, 4) == -4


def test_mul():
    """ mul integers validation """
    assert mul(3, 4) == 12
    assert mul(-2, 3) == -6

def test_div():
    """ div integers validation """
    assert div(4, 2) == 2
    assert div(1, 2) == 0.5

    with pytest.raises(ZeroDivisionError) as exc_info:
        div(10, 0)
    assert "Division par zéro impossible." == str(exc_info.value)


def test_sin():
    assert pytest.approx(sin(0)) == 0
    assert pytest.approx(sin(math.pi / 2)) == 1
    assert pytest.approx(sin(math.pi)) == 0
    assert pytest.approx(sin(3 * math.pi / 2)) == -1

def test_racineCarree():
    assert racineCarree(25) == 5
    assert racineCarree(9) == 3


@pytest.mark.parametrize(
    "a, b, expected",
    [
        (0.1, 0.2, 0.3),
        (1.5, 2.5, 4.0),
    ],
)
def test_add_floats(a, b, expected):
    """ add floats validation """
    assert add(a, b) == pytest.approx(expected)

def test_racineCarree_negative():
    with pytest.raises(ValueError):
	racineCarree(-10)
