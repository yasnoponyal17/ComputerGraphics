import sys
import numpy as np
import pygame
from pygame.locals import QUIT


def to_screen(x: float, y: float, origin=(140, 430), scale=25):
    return int(origin[0] + x * scale), int(origin[1] - y * scale)


def main():
    # Отрезок задан двумя точками: (1, 1) -> (4, 3)
    segment = np.array([
        [1.0, 1.0],
        [4.0, 3.0],
    ], dtype=float)

    T = np.array([
        [1.0, 3.0],
        [4.0, 1.0],
    ], dtype=float)

    transformed = segment @ T

    pygame.init()
    screen = pygame.display.set_mode((750, 520))
    pygame.display.set_caption("Задача 3: Преобразование отрезка")
    font = pygame.font.SysFont("Arial", 16)
    clock = pygame.time.Clock()

    origin = (140, 430)
    scale = 25

    while True:
        for event in pygame.event.get():
            if event.type == QUIT:
                pygame.quit()
                sys.exit()

        screen.fill((255, 255, 255))

        pygame.draw.line(screen, (190, 190, 190), (0, origin[1]), (750, origin[1]), 1)
        pygame.draw.line(screen, (190, 190, 190), (origin[0], 0), (origin[0], 520), 1)

        a1 = to_screen(float(segment[0, 0]), float(segment[0, 1]), origin, scale)
        a2 = to_screen(float(segment[1, 0]), float(segment[1, 1]), origin, scale)
        pygame.draw.line(screen, (0, 110, 220), a1, a2, width=3)
        screen.blit(font.render("Исходный отрезок", True, (0, 110, 220)), (a2[0] + 8, a2[1] - 10))

        b1 = to_screen(float(transformed[0, 0]), float(transformed[0, 1]), origin, scale)
        b2 = to_screen(float(transformed[1, 0]), float(transformed[1, 1]), origin, scale)
        pygame.draw.line(screen, (220, 40, 40), b1, b2, width=3)
        screen.blit(font.render("Преобразованный отрезок", True, (220, 40, 40)), (b2[0] + 8, b2[1] - 10))

        pygame.display.update()
        clock.tick(30)


if __name__ == "__main__":
    main()