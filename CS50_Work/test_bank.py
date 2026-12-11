from CS50_Work.bank import value  # Pull value() directly from bank.py so pytest can test it


def test_hello():
    # Anything starting with "hello" (any casing) should return 0
    assert value("hello") == 0
    assert value("Hello, Newman") == 0
    assert value("HELLO THERE") == 0


def test_h_prefix():
    # Starts with "h" (not "hello") -> must return 20, case-insensitive
    assert value("hey") == 20
    assert value("How you doing?") == 20
    assert value("Hi!") == 20


def test_other_greetings():
    # Anything else -> must return 100
    assert value("What's up?") == 100
    assert value("good morning") == 100
    assert value("123") == 100