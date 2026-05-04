from src.find_first_last_position import search_range


def test_example_target_present_twice():
    assert search_range([5, 7, 7, 8, 8, 10], 8) == [3, 4]


def test_example_target_absent():
    assert search_range([5, 7, 7, 8, 8, 10], 6) == [-1, -1]


def test_empty_array():
    assert search_range([], 0) == [-1, -1]


def test_single_match():
    assert search_range([1], 1) == [0, 0]


def test_single_non_match():
    assert search_range([1], 2) == [-1, -1]


def test_all_elements_match():
    assert search_range([4, 4, 4, 4, 4], 4) == [0, 4]


def test_target_at_edges():
    assert search_range([1, 1, 2, 3, 4, 5, 5], 1) == [0, 1]
    assert search_range([1, 1, 2, 3, 4, 5, 5], 5) == [5, 6]


def test_negative_values():
    assert search_range([-5, -3, -3, -3, 0, 2], -3) == [1, 3]


def test_target_smaller_than_all():
    assert search_range([2, 4, 6, 8], 1) == [-1, -1]


def test_target_larger_than_all():
    assert search_range([2, 4, 6, 8], 9) == [-1, -1]


def test_two_element_array():
    assert search_range([1, 2], 1) == [0, 0]
    assert search_range([1, 2], 2) == [1, 1]
    assert search_range([1, 1], 1) == [0, 1]
