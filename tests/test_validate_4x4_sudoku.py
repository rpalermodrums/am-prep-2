from src.validate_4x4_sudoku import is_valid_4x4_sudoku


def test_valid_partial_board():
    board = [
        ["1", ".", ".", "4"],
        [".", "3", ".", "."],
        [".", "1", "4", "."],
        ["2", ".", ".", "3"],
    ]
    assert is_valid_4x4_sudoku(board) is True


def test_valid_full_board():
    board = [
        ["1", "2", "3", "4"],
        ["3", "4", "1", "2"],
        ["2", "1", "4", "3"],
        ["4", "3", "2", "1"],
    ]
    assert is_valid_4x4_sudoku(board) is True


def test_row_duplicate_is_invalid():
    board = [
        ["1", "1", ".", "."],
        [".", ".", ".", "."],
        [".", ".", ".", "."],
        [".", ".", ".", "."],
    ]
    assert is_valid_4x4_sudoku(board) is False


def test_column_duplicate_is_invalid():
    board = [
        ["2", ".", ".", "."],
        [".", ".", ".", "."],
        ["2", ".", ".", "."],
        [".", ".", ".", "."],
    ]
    assert is_valid_4x4_sudoku(board) is False


def test_box_duplicate_is_invalid():
    board = [
        ["3", ".", ".", "."],
        [".", "3", ".", "."],
        [".", ".", ".", "."],
        [".", ".", ".", "."],
    ]
    assert is_valid_4x4_sudoku(board) is False


def test_invalid_cell_value_is_invalid():
    board = [
        ["1", ".", ".", "5"],
        [".", ".", ".", "."],
        [".", ".", ".", "."],
        [".", ".", ".", "."],
    ]
    assert is_valid_4x4_sudoku(board) is False


def test_zero_is_invalid_cell_value():
    board = [
        ["0", ".", ".", "."],
        [".", ".", ".", "."],
        [".", ".", ".", "."],
        [".", ".", ".", "."],
    ]
    assert is_valid_4x4_sudoku(board) is False


def test_wrong_number_of_rows_is_invalid():
    board = [
        ["1", ".", ".", "4"],
        [".", "3", ".", "."],
        [".", "1", "4", "."],
    ]
    assert is_valid_4x4_sudoku(board) is False


def test_wrong_number_of_columns_is_invalid():
    board = [
        ["1", ".", ".", "4"],
        [".", "3", "."],
        [".", "1", "4", "."],
        ["2", ".", ".", "3"],
    ]
    assert is_valid_4x4_sudoku(board) is False
