"""Headless smoke test for the optional pygame visualisation (skipped without pygame)."""

import os

import pytest

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("PYGAME_HIDE_SUPPORT_PROMPT", "1")
pygame = pytest.importorskip("pygame")

import PySudoku  # noqa: E402
import solution  # noqa: E402
import utils  # noqa: E402


def test_play_draws_board_and_exits_on_quit(monkeypatch):
    grid = "2.............62....1....7...6..8...3...9...7...6..4...4....8....52.............3"
    result = solution.solve(grid)
    monkeypatch.setattr(pygame.event, "get", lambda: [pygame.event.Event(pygame.QUIT)])

    with pytest.raises(SystemExit):
        PySudoku.play(utils.grid2values(grid), result, {})


@pytest.mark.parametrize(("x", "y", "expected"), [(0, 0, (38, 35)), (4, 4, (327, 328))])
def test_square_position_matches_board_image(x, y, expected):
    assert PySudoku.square_position(x, y) == expected
