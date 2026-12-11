from CS50_Work.twttr import shorten  # Pull shorten straight from twttr.py so pytest can test it


def test_lowercase():
    # Lowercase vowels catch the L, consonants stay locked in
    assert shorten("twitter") == "twttr"
    assert shorten("hello") == "hll"


def test_uppercase():
    # Big vowels get evicted too — forgetting AEIOU is a classic rookie L
    assert shorten("TWITTER") == "TWTTR"
    assert shorten("AEIOU") == ""


def test_mixed_case():
    # Random upper/lower mix shouldn't fumble the filter
    assert shorten("TwItTeR") == "TwtTR"


def test_numbers_and_punctuation():
    # Numbers, spaces, and punctuation passed the vibe check — keep 'em untouched
    assert shorten("CS50P!") == "CS50P!"
    assert shorten("123, abc.") == "123, bc."


def test_empty_string():
    # Empty string in -> empty string out, zero drama
    assert shorten("") == ""