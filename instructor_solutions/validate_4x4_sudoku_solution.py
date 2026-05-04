def is_valid_4x4_sudoku(board: list[list[str]]) -> bool:
    valid_values = {"1", "2", "3", "4", "."}

    if len(board) != 4:
        return False
    if any(len(row) != 4 for row in board):
        return False

    for row in board:
        for value in row:
            if value not in valid_values:
                return False

    def no_duplicates(values: list[str]) -> bool:
        seen = set()
        for value in values:
            if value == ".":
                continue
            if value in seen:
                return False
            seen.add(value)
        return True

    for r in range(4):
        if not no_duplicates(board[r]):
            return False

    for c in range(4):
        if not no_duplicates([board[r][c] for r in range(4)]):
            return False

    for box_r in (0, 2):
        for box_c in (0, 2):
            cells = [
                board[r][c]
                for r in range(box_r, box_r + 2)
                for c in range(box_c, box_c + 2)
            ]
            if not no_duplicates(cells):
                return False

    return True
