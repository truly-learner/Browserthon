import pytest  # Needed for pytest.raises when checking ValueError / ZeroDivisionError
from CS50_Work.fuel import convert, gauge  # Pull both helpers directly from fuel.py


def test_convert_valid():
    # Valid fractions return rounded int percentages, not strings or floats
    assert convert("1/2") == 50
    assert convert("3/4") == 75
    assert convert("1/3") == 33
    assert convert("2/3") == 67
    assert convert("0/4") == 0
    assert convert("4/4") == 100


def test_convert_errors():
    # Division by zero must raise ZeroDivisionError
    with pytest.raises(ZeroDivisionError):
        convert("1/0")
        convert("0/0")

    # Bad numbers, X > Y, or negative values must raise ValueError
    for bad in ["cat/dog", "1.5/2", "3/2", "-1/4", "1/-4", "1/2/3", "abc"]:
        with pytest.raises(ValueError):
            convert(bad)


def test_gauge_thresholds():
    # Boundary checks: <= 1 -> "E", >= 99 -> "F", middle -> "Z%"
    assert gauge(0) == "E"
    assert gauge(1) == "E"
    assert gauge(99) == "F"
    assert gauge(100) == "F"
    assert gauge(50) == "50%"
    assert gauge(25) == "25%"