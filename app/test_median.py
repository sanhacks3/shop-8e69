from median import median


def test_median_empty_returns_none():
    assert median([]) is None


def test_median_single_item():
    assert median([5]) == 5


def test_median_odd_length():
    assert median([3, 1, 2]) == 2


def test_median_even_length():
    assert median([4, 1, 3, 2]) == 3


def test_median_unsorted_input():
    assert median([10, 2, 8, 6, 4]) == 6
