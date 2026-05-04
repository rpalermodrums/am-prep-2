# Instructor Notes

These files contain reference implementations and source calibration notes.
Keep this directory out of view during mock interviews.

## Public-source calibration

- `01_find_first_last_position` is based on the commonly reported Pinterest-tagged
  problem "Find First and Last Position of Element in Sorted Array".
- `02_weak_characters` is based on the Pinterest-tagged problem "The Number of Weak
  Characters in the Game", which is commonly categorized with array/sort/stack/greedy patterns.
- `03_pin_column_allocator` is based on publicly reported Pinterest pin-layout / least-filled-column
  allocation prompts.
- `04_validate_4x4_sudoku` is based on the publicly reported Pinterest apprenticeship prompt
  summarized as: "validate a four by four sudoku board".

## Suggested mock format

1. Let the candidate read the prompt file only.
2. Ask them to restate the problem and provide at least one additional example.
3. Let them implement in `src/`.
4. Run `pytest`.
5. Ask for complexity after the tests pass or after time expires.
