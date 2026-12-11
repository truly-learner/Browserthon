from CS50_Work.plates import is_valid  # Pull is_valid straight from plates.py so pytest can test it


def test_length():
    # Too short (1 char) or too long (7+ chars) gotta take the L
    assert is_valid("H") is False
    assert is_valid("OUTATIME") is False
    assert is_valid("CS50") is True
    assert is_valid("ABCDEF") is True


def test_start_letters():
    # First two spots gotta be letters — numbers or symbols up front ain't it
    assert is_valid("50CS") is False
    assert is_valid("C5") is False
    assert is_valid("12") is False
    assert is_valid("CS") is True


def test_numbers_and_zero():
    # Numbers can't start with 0, and letters can't sneak in after a number
    assert is_valid("CS05") is False
    assert is_valid("CS50P") is False
    assert is_valid("CS50") is True
    assert is_valid("AAA222") is True


def test_punctuation_and_spaces():
    # Periods, commas, spaces, and symbols get yeeted immediately
    assert is_valid("PI3.14") is False
    assert is_valid("HELLO, WORLD") is False
    assert is_valid("CS 50") is False