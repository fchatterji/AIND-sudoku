# AIND Sudoku

A diagonal sudoku solver using constraint propagation (eliminate, only choice, naked twins) and depth-first search, built for the Udacity Artificial Intelligence Nanodegree.

## Status
Done. Coursework from 2017, revived in 2026 to run on Python 3.12 with uv, pytest, ruff and CI; the solving algorithms are unchanged.

## Quick start
```powershell
uv sync                 # solver + dev tools
uv run python solution.py
```
Optional pygame visualisation:
```powershell
uv sync --extra viz
uv run python solution.py
```

## Usage
- `uv run python solution.py` prints the example diagonal puzzle, solves it and prints the result. With the `viz` extra installed it then opens a pygame window that replays the solve step by step; close the window to exit. Without pygame it prints a note and skips the window.
- From Python:
  ```python
  from solution import solve
  from utils import display

  display(solve("2.............62....1....7...6..8...3...9...7...6..4...4....8....52.............3"))
  ```
  A grid is 81 characters read row by row, `.` for empty boxes. `solve()` returns a `{'A1': '2', ...}` dict, or `False` if the puzzle has no solution; malformed grids raise `ValueError`.

## Project structure
```
solution.py            units/peers (rows, columns, squares, both diagonals) and the strategies:
                       naked_twins, eliminate, only_choice, reduce_puzzle, search, solve
utils.py               board helpers: cross, grid2values, values2grid, display,
                       assign_value + history (records each assignment), reconstruct
PySudoku.py            pygame visualisation that replays the recorded assignments
objects/SudokuSquare.py  pygame tile drawing for one box
images/                board background image for the visualisation
tests/                 pytest suite (Udacity's original cases + strategy/search/visualisation tests)
```

## Development
```powershell
uv sync --all-extras
uv run pytest           # tests
uv run ruff check .     # lint
uv run ruff format .    # format
```
Tests cover unit/peer construction, grid parsing and validation, each strategy, full solves of two diagonal puzzles, unsolvable grids, history replay, and a headless pygame smoke test (`SDL_VIDEODRIVER=dummy`; skipped if pygame is not installed). CI (`.github/workflows/ci.yml`) runs lint and tests on Python 3.12.

## Notes
- State in 2026: the code still ran and Udacity's local tests passed on Python 3.12. What no longer worked: the Anaconda `aind` environment and the `udacity submit` project assistant (course tooling, retired); the visualisation only ever showed the starting board because assignments were never recorded in `history`, and it relied on the working directory to find its image and modules. These were fixed; the course setup was replaced with uv.
- Small behaviour fixes: `search()` returns `False` (not `None`) when no branch works; `grid2values()` validates its input.
- As in the original submission, `naked_twins()` is implemented and tested but `reduce_puzzle()` does not call it; puzzles are solved with eliminate, only choice and search.
- Starter code (utils.py, PySudoku.py, objects/, images/, tests/test_solution.py, the solution.py skeleton) is from [udacity/AIND-Sudoku](https://github.com/udacity/AIND-Sudoku), MIT licensed; see LICENSE.
