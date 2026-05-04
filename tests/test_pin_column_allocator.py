import pytest

from src.pin_column_allocator import allocate_pins


def test_three_columns_example():
    assert allocate_pins(3, [5, 3, 4, 2, 6, 1]) == [0, 1, 2, 1, 2, 0]


def test_two_columns_example():
    assert allocate_pins(2, [2, 3, 1, 5]) == [0, 1, 0, 0]


def test_one_column():
    assert allocate_pins(1, [4, 2, 7]) == [0, 0, 0]


def test_empty_posts():
    assert allocate_pins(3, []) == []


def test_ties_choose_leftmost_column():
    assert allocate_pins(3, [1, 1, 1, 1, 1, 1]) == [0, 1, 2, 0, 1, 2]


def test_later_ties_choose_leftmost_among_minimums():
    # Heights progress:
    # [0,0,0] -> post 4 to 0: [4,0,0]
    # post 4 to 1: [4,4,0]
    # post 8 to 2: [4,4,8]
    # post 2 to 0 because columns 0 and 1 tie at height 4.
    assert allocate_pins(3, [4, 4, 8, 2]) == [0, 1, 2, 0]


def test_invalid_column_count():
    with pytest.raises(ValueError):
        allocate_pins(0, [1, 2, 3])
