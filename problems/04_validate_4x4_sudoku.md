# 04. Validate 4x4 Sudoku Board

**Difficulty:** Easy

## Prompt

Given a 4x4 Sudoku board, determine whether the current board state is valid.

A valid board must satisfy all of the following:

- Each row contains no duplicate digits from `"1"` through `"4"`.
- Each column contains no duplicate digits from `"1"` through `"4"`.
- Each 2x2 sub-box contains no duplicate digits from `"1"` through `"4"`.

Empty cells are represented by `"."` and should be ignored.

Return `True` if the board is valid; otherwise return `False`.

## Function Signature

```python
def is_valid_4x4_sudoku(board: list[list[str]]) -> bool:
```

## Examples

### Example 1

```python
board = [
    ["1", ".", ".", "4"],
    [".", "3", ".", "."],
    [".", "1", "4", "."],
    ["2", ".", ".", "3"],
]
```

Expected output:

```python
True
```

### Example 2

```python
board = [
    ["1", "1", ".", "."],
    [".", ".", ".", "."],
    [".", ".", ".", "."],
    [".", ".", ".", "."],
]
```

Expected output:

```python
False
```

## Constraints

- `board` should contain exactly 4 rows.
- Each row should contain exactly 4 cells.
- Valid cell values are `"1"`, `"2"`, `"3"`, `"4"`, and `"."`.

If the board has invalid dimensions or contains an invalid cell value, return `False`.
