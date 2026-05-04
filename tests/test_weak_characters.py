from src.weak_characters import number_of_weak_characters


def test_no_weak_characters_when_strengths_cross():
    assert number_of_weak_characters([[5, 5], [6, 3], [3, 6]]) == 0


def test_one_weak_character():
    assert number_of_weak_characters([[2, 2], [3, 3]]) == 1


def test_example_with_large_attack_lower_defense():
    assert number_of_weak_characters([[1, 5], [10, 4], [4, 3]]) == 1


def test_equal_attack_does_not_make_character_weak():
    assert number_of_weak_characters([[5, 5], [5, 6], [6, 4]]) == 0


def test_multiple_weak_characters():
    assert number_of_weak_characters([[1, 1], [2, 2], [3, 3], [3, 1]]) == 2


def test_duplicates_can_both_be_weak():
    assert number_of_weak_characters([[1, 1], [1, 1], [2, 2]]) == 2


def test_single_character():
    assert number_of_weak_characters([[10, 10]]) == 0


def test_unsorted_input():
    properties = [[7, 9], [10, 7], [6, 9], [10, 4], [9, 8], [8, 10], [11, 11]]
    assert number_of_weak_characters(properties) == 6
