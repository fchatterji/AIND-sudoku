import pygame


def AAfilledRoundedRect(surface, rect, color, radius=0.4):
    """
    AAfilledRoundedRect(surface,rect,color,radius=0.4)

    surface : destination
    rect    : rectangle
    color   : rgb or rgba
    radius  : 0 <= radius <= 1
    """

    rect = pygame.Rect(rect)
    color = pygame.Color(*color)
    alpha = color.a
    color.a = 0
    pos = rect.topleft
    rect.topleft = 0, 0
    rectangle = pygame.Surface(rect.size, pygame.SRCALPHA)

    circle = pygame.Surface([min(rect.size) * 3] * 2, pygame.SRCALPHA)
    pygame.draw.ellipse(circle, (0, 0, 0), circle.get_rect(), 0)
    circle = pygame.transform.smoothscale(circle, [int(min(rect.size) * radius)] * 2)

    radius = rectangle.blit(circle, (0, 0))
    radius.bottomright = rect.bottomright
    rectangle.blit(circle, radius)
    radius.topright = rect.topright
    rectangle.blit(circle, radius)
    radius.bottomleft = rect.bottomleft
    rectangle.blit(circle, radius)

    rectangle.fill((0, 0, 0), rect.inflate(-radius.w, 0))
    rectangle.fill((0, 0, 0), rect.inflate(0, -radius.h))

    rectangle.fill(color, special_flags=pygame.BLEND_RGBA_MAX)
    rectangle.fill((255, 255, 255, alpha), special_flags=pygame.BLEND_RGBA_MIN)

    return surface.blit(rectangle, pos)


class SudokuSquare:
    """A sudoku square drawn as a rounded tile; filled squares are teal, empty ones white."""

    def __init__(self, number=None, offsetX=0, offsetY=0):
        if number is not None:
            number = str(number)
            self.color = (2, 204, 186)
        else:
            number = ""
            self.color = (255, 255, 255)
        self.font = pygame.font.SysFont("opensans", 21)
        self.text = self.font.render(number, 1, (255, 255, 255))
        self.textpos = self.text.get_rect().move(offsetX + 17, offsetY + 4)
        self.offsetX = offsetX
        self.offsetY = offsetY

    def draw(self):
        screen = pygame.display.get_surface()
        AAfilledRoundedRect(screen, (self.offsetX, self.offsetY, 45, 40), self.color)
        screen.blit(self.text, self.textpos)
