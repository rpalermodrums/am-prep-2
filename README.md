# Pinterest-Style LeetCode Practice — Round 2

A standalone Python practice repo with four interview-style coding problems.

The candidate-facing problem files are intentionally plain: they include the prompt,
function signature, examples, and constraints, without solution strategies or hidden hints.

## Problems

Listed in approximate order of difficulty (easiest first):

1. Validate 4x4 Sudoku Board (Easy)
2. Compress a String (Easy-Medium)
3. Find First and Last Position of Element in Sorted Array (Medium)
4. Pin Column Allocator (Medium)

## Setup

```bash
bash scripts/setup.sh
source .venv/bin/activate
```

## Run tests

```bash
pytest
```

or:

```bash
bash scripts/test.sh
```

## Workflow for the candidate

1. Read the prompt for one problem in `problems/0N_*.md`.
2. Implement the matching function in `src/<name>.py`. The starters raise
   `NotImplementedError` until you replace the body.
3. Run `pytest tests/test_<name>.py -v` to check just that problem, or `pytest`
   for everything.

Reference implementations are kept separately in `instructor_solutions/` and
should not be opened during a mock. See `instructor_solutions/README.md` for the
suggested mock format.
