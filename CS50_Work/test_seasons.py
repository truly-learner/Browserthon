from datetime import date
import pytest
from CS50_Work.seasons import format_minutes, minutes_since, parse_date


def test_parse_date_valid():
    assert parse_date("2000-01-01") == date(2000, 1, 1)
    assert parse_date("1999-12-31") == date(1999, 12, 31)


def test_parse_date_invalid_exits():
    with pytest.raises(SystemExit):
        parse_date("January 1, 1999")
    with pytest.raises(SystemExit):
        parse_date("2000/01/01")
    with pytest.raises(SystemExit):
        parse_date("2000-02-30")


def test_minutes_and_formatting():
    # Non-leap 365-day span: 2023-01-01 to 2024-01-01
    mins = minutes_since(date(2023, 1, 1), date(2024, 1, 1))
    assert mins == 525600
    assert format_minutes(mins) == "Five hundred twenty-five thousand, six hundred minutes"

    # Leap-day included: 2023-12-06 to 2024-12-06 (includes Feb 29, 2024)
    leap_mins = minutes_since(date(2023, 12, 6), date(2024, 12, 6))
    assert leap_mins == 527040
    assert format_minutes(leap_mins) == "Five hundred twenty-seven thousand forty minutes"