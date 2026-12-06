import sys
from pathlib import Path

import pygame

from objects import SudokuSquare
from utils import cols, reconstruct, rows

BOARD_IMAGE = Path(__file__).parent / "images" / "sudoku-board-bare.jpg"


def square_position(x, y):
    """Return the pixel offset of the square in column ``x`` and row ``y`` on the board image."""
    start_x = x * 57 + (38, 99, 159)[x // 3]
    start_y = y * 57 + (35, 100, 165)[y // 3]
    return start_x, start_y


def play(values, result, history):
    assignments = reconstruct(result, history)
    pygame.init()

    screen = pygame.display.set_mode((700, 700))
    background_image = pygame.image.load(BOARD_IMAGE).convert()
    clock = pygame.time.Clock()

    while True:
        pygame.event.pump()
        squares = []
        for y in range(9):
            for x in range(9):
                start_x, start_y = square_position(x, y)
                string_number = values[rows[y] + cols[x]]
                if len(string_number) > 1 or string_number in ("", "."):
                    number = None
                else:
                    number = int(string_number)
                squares.append(SudokuSquare.SudokuSquare(number, start_x, start_y))

        screen.blit(background_image, (0, 0))
        for square in squares:
            square.draw()

        pygame.display.flip()
        clock.tick(5)

        if not assignments:
            break
        box, value = assignments.pop(0)
        values[box] = value

    # leave the board showing until the window is closed
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
