from src.string_compression import compress


def test_empty_string():
    assert compress("") == ""


def test_single_char_returns_original():
    assert compress("a") == "a"


def test_no_repeats_returns_original():
    assert compress("abcdef") == "abcdef"


def test_compressed_equal_length_returns_original():
    assert compress("aabb") == "aabb"


def test_basic_compression():
    assert compress("aabcccccaaa") == "a2b1c5a3"


def test_all_same_char():
    assert compress("aaaaa") == "a5"


def test_two_long_runs():
    assert compress("aaabbb") == "a3b3"


def test_double_digit_run_length():
    assert compress("a" * 11) == "a11"


def test_run_at_end_of_string():
    # "a1b1c3" is 6, original "abccc" is 5 -> return original
    assert compress("abccc") == "abccc"
    # "a1b1c4" is 6, original "abcccc" is 6 -> tie, return original
    assert compress("abcccc") == "abcccc"
    # "a1b1c5" is 6, original "abccccc" is 7 -> compressed wins
    assert compress("abccccc") == "a1b1c5"
