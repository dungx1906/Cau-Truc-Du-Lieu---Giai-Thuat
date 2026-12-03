from count_digits import count_digits


def test_single_digit():
    assert count_digits(7) == 1


def test_multiple_digits():
    assert count_digits(12345) == 5


def test_zero():
    assert count_digits(0) == 1


def test_negative_single_digit():
    assert count_digits(-7) == 1


def test_negative_multiple_digits():
    assert count_digits(-12345) == 5


def test_trailing_zeros():
    assert count_digits(1000) == 4


def test_boundary_nine():
    assert count_digits(9) == 1


def test_boundary_ten():
    assert count_digits(10) == 2


def test_maximum():
    assert count_digits(10**18) == 19


def test_minimum():
    assert count_digits(-(10**18)) == 19
