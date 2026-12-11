from CS50_Work.um import count


def test_single_and_punctuation():
    assert count("um") == 1
    assert count("um?") == 1
    assert count("hello, um, world") == 1
    assert count("Um, thanks, um...") == 2


def test_case_insensitivity():
    assert count("UM") == 1
    assert count("Um, thanks for the album.") == 1
    assert count("um, UM, uM, Um") == 4


def test_substrings_and_empty():
    assert count("yummy") == 0
    assert count("album") == 0
    assert count("umbrella") == 0
    assert count("") == 0
    assert count("   ") == 0