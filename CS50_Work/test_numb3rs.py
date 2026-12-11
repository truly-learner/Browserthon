from CS50_Work.numb3rs import validate


def test_valid_addresses():
    assert validate("0.0.0.0") is True
    assert validate("127.0.0.1") is True
    assert validate("255.255.255.0") is True
    assert validate("255.255.255.255") is True


def test_out_of_range_octets():
    assert validate("275.3.6.28") is False
    assert validate("127.300.0.1") is False
    assert validate("512.512.512.512") is False
    assert validate("1.2.3.1000") is False


def test_leading_zeros_and_invalid_formats():
    assert validate("192.168.001.1") is False
    assert validate("01.2.3.4") is False
    assert validate("1.2.3") is False
    assert validate("1.2.3.4.5") is False
    assert validate("1.2.3.") is False
    assert validate("cat") is False
    assert validate("") is False