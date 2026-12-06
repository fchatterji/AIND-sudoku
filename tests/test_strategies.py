"""Tests for the board helpers, constraint strategies and search in solution.py."""

import pytest

import solution
import utils

DIAGONAL_GRID = "2.............62....1....7...6..8...3...9...7...6..4...4....8....52.............3"
HARD_GRID = "9.1....8.8.5.7..4.2.4....6...7......5..............83.3..6......9................"


def assert_valid_solution(grid, result):
    assert result, "expected a solution"
    for unit in solution.unitlist:
        assert sorted(result[box] for box in unit) == list("123456789")
    for box, given in zip(utils.boxes, grid, strict=True):
        if given != ".":
            assert result[box] == given


def test_unitlist_has_rows_columns_squares_and_two_diagonals():
    assert len(solution.unitlist) == 9 + 9 + 9 + 2
    assert ["A1", "B2", "C3", "D4", "E5", "F6", "G7", "H8", "I9"] in solution.unitlist
    assert ["I1", "H2", "G3", "F4", "E5", "D6", "C7", "B8", "A9"] in solution.unitlist


@pytest.mark.parametrize(
    ("box", "unit_count", "peer_count"),
    [("A2", 3, 20), ("A1", 4, 26), ("E5", 5, 32)],
)
def test_diagonal_boxes_have_extra_units_and_peers(box, unit_count, peer_count):
    assert len(solution.units[box]) == unit_count
    assert len(solution.peers[box]) == peer_count
    assert box not in solution.peers[box]


def test_grid_round_trip():
    values = utils.grid2values(DIAGONAL_GRID)
    assert values["A1"] == "2"
    assert values["A2"] == "123456789"
    assert utils.values2grid(values) == DIAGONAL_GRID


@pytest.mark.parametrize("grid", ["", "1" * 80, "0" + "." * 80, "x" * 81])
def test_grid2values_rejects_malformed_grids(grid):
    with pytest.raises(ValueError):
        utils.grid2values(grid)


def test_eliminate_removes_solved_digit_from_peers_only():
    values = utils.grid2values("5" + "." * 80)
    result = solution.eliminate(values)
    for peer in solution.peers["A1"]:
        assert "5" not in result[peer]
    assert result["B4"] == "123456789"


def test_only_choice_assigns_the_single_possible_box():
    values = utils.grid2values("." * 81)
    for box in ["A1", "A2", "A3", "A4", "A5", "A6", "A7", "A8"]:
        values[box] = "12345678"
    solution.only_choice(values)
    assert values["A9"] == "9"


def test_naked_twins_removes_twin_digits_from_shared_peers():
    values = utils.grid2values("." * 81)
    values["A2"] = values["A3"] = "45"
    values["A5"] = "1456"
    values["B1"] = "45789"
    result = solution.naked_twins(values)
    assert result["A2"] == result["A3"] == "45"
    assert result["A5"] == "16"  # shares row A with both twins
    assert result["B1"] == "789"  # shares the top-left square with both twins
    assert result["D2"] == "123456789"  # peer of A2 only


def test_reduce_puzzle_detects_contradiction():
    values = utils.grid2values("11" + "." * 79)
    assert solution.reduce_puzzle(values) is False


@pytest.mark.parametrize("grid", [DIAGONAL_GRID, HARD_GRID])
def test_solve_returns_valid_diagonal_solution(grid):
    assert_valid_solution(grid, solution.solve(grid))


def test_solve_returns_false_for_unsolvable_grid():
    assert solution.solve("11" + "." * 79) is False


def test_history_replays_to_the_solution():
    utils.history.clear()
    result = solution.solve(HARD_GRID)
    values = utils.grid2values(HARD_GRID)
    for box, value in utils.reconstruct(result, utils.history):
        values[box] = value
    assert values == result
