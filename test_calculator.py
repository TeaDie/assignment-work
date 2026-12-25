import pytest

from calculator import Calculator

calc = Calculator()


@pytest.mark.parametrize("a, b, expected", [
    (7, 5, 12), (-3, 3, 0), (0, 9, 9),
    (-2, -4, -6), (0.1, 0.2, 0.3),
])
def test_add(a, b, expected):
    assert calc.add(a, b) == pytest.approx(expected)


@pytest.mark.parametrize("a, b, expected", [
    (12, 3, 4), (7, 2, 3.5), (0, 8, 0),
    (-9, 3, -3), (-8, -2, 4),
])
def test_divide(a, b, expected):
    assert calc.divide(a, b) == pytest.approx(expected)


@pytest.mark.parametrize("a", [5, -5, 0])
def test_zero_division(a):
    with pytest.raises(ZeroDivisionError, match="Делить на ноль нельзя"):
        calc.divide(a, 0)


@pytest.mark.parametrize("n, expected", [
    (-7, False), (0, False), (1, False), (2, True),
    (3, True), (4, False), (49, False), (97, True),
])
def test_prime(n, expected):
    assert calc.is_prime_number(n) is expected
