# Instructor Notes

These files contain reference implementations and source calibration notes.
Keep this directory out of view during mock interviews.

## Public-source calibration

Problems are ordered easiest-first:

- `01_validate_4x4_sudoku` is based on the publicly reported Pinterest apprenticeship prompt
  summarized as: "validate a four by four sudoku board".
- `02_string_compression` is the classic "Cracking the Coding Interview" run-length
  compression prompt — return the compressed form only when it is strictly shorter than
  the input.
- `03_find_first_last_position` is based on the commonly reported Pinterest-tagged
  problem "Find First and Last Position of Element in Sorted Array".
- `04_pin_column_allocator` is based on publicly reported Pinterest pin-layout /
  least-filled-column allocation prompts.

## Suggested mock format

1. Let the candidate read the prompt file only.
2. Ask them to restate the problem and provide at least one additional example.
3. Let them implement in `src/`.
4. Run `pytest`.
5. Ask for complexity after the tests pass or after time expires.
