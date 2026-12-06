# AIND Sudoku

Diagonal sudoku solver (constraint propagation + depth-first search) from the Udacity AI Nanodegree. Plain Python 3.12, managed with uv; pygame is an optional extra for the visualisation.

## Commands
- Install: `uv sync` (add `--extra viz` or `--all-extras` for pygame)
- Run: `uv run python solution.py` (with pygame installed this opens a window that blocks until closed; don't run it that way in an agent session, use the tests instead)
- Test: `uv run pytest`
- Lint / format: `uv run ruff check .` and `uv run ruff format .`

## Architecture
- `utils.py`: board representation. Boxes are `'A1'..'I9'`; a board is a dict box -> candidate digits string. `grid2values`/`values2grid` convert from/to 81-char grids. `assign_value` updates a box and records solved-box assignments in the module-level `history` dict; `reconstruct` turns that history into the list of steps from the start grid to a result.
- `solution.py`: builds `unitlist` (rows, columns, 3x3 squares, two diagonals), `units` and `peers` at import time, then the strategies `eliminate`, `only_choice`, `naked_twins`, `reduce_puzzle` (eliminate + only choice until stalled) and `search` (DFS on the box with fewest candidates). `solve(grid)` = `search(grid2values(grid))`.
- `PySudoku.py` + `objects/SudokuSquare.py`: pygame replay of `history` over `images/sudoku-board-bare.jpg`.

## Conventions
- Keep the algorithms as they are (this is a finished course project); `reduce_puzzle` intentionally does not call `naked_twins`.
- Every board update in solution.py goes through `assign_value` so the visualisation history stays complete.
- Strategies mutate and return the `values` dict; failures return `False`.
- ruff (line length 100), LF line endings, numpy-style docstrings as in the starter code.

## Rules
- Tests must stay headless: use `SDL_VIDEODRIVER=dummy` and never open a pygame window.
- Keep Udacity's copyright line in LICENSE and the original cases in `tests/test_solution.py`.
- Public repo: no secrets or personal data.
- Default branch is `master`: commit on it and push.
