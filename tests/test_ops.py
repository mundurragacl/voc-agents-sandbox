import pytest

from calculator import add, divide, multiply, subtract


def test_add():
    assert add(2, 3) == 5


def test_subtract():
    assert subtract(10, 4) == 6


def test_multiply():
    assert multiply(3, 4) == 12


def test_divide_returns_true_quotient():
    assert divide(7, 2) == 3.5


def test_divide_negative_returns_true_quotient():
    assert divide(-7, 2) == -3.5


def test_divide_fraction_is_not_floored():
    assert divide(1, 3) == pytest.approx(1 / 3)


def test_divide_by_zero_raises():
    with pytest.raises(ZeroDivisionError):
        divide(1, 0)
