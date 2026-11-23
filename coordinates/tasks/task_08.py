import sys
import numpy as np
import pygame
from pygame.locals import QUIT


def to_screen(x: float, y: float, origin=(140, 460), view_scale=0.45):
    return int(origin[0] + x * view_scale), int(origin[1] - y * view_scale)


def main():
    L = np.array([
        [8.0, 1.0],
        [7.0, 3.0],
        [6.0, 2.0],
    ], dtype=float)

    T = np.array([
        [0.0, 1.0],
        [1.0, 0.0],
    ], dtype=float)

    L_px = L * 100.0
    L_ref = L_px @ T

    print("Исходный L:\n", L)
    print("L * 100:\n", L_px)
    print("После отражения ((L * 100) @ T):\n", L_ref)

    pygame.init()
    screen = pygame.display.set_mode((740, 560))
    pygame.display.set_caption("Задача 8: Отражение треугольника относительно y = x")
    font = pygame.font.SysFont("Arial", 16)
    clock = pygame.time.Clock()

    origin = (140, 460)
    view_scale = 0.45

    while True:
        for event in pygame.event.get():
            if event.type == QUIT:
                pygame.quit()
                sys.exit()

        screen.fill((255, 255, 255))
        pygame.draw.line(screen, (190, 190, 190), (0, origin[1]), (740, origin[1]), 1)
        pygame.draw.line(screen, (190, 190, 190), (origin[0], 0), (origin[0], 560), 1)

        # Линия симметрии y = x
        pygame.draw.line(
            screen,
            (150, 150, 150),
            to_screen(0.0, 0.0, origin, view_scale),
            to_screen(900.0, 900.0, origin, view_scale),
            1,
        )

        poly_orig = [to_screen(float(L_px[i, 0]), float(L_px[i, 1]), origin, view_scale) for i in range(3)]
        poly_ref = [to_screen(float(L_ref[i, 0]), float(L_ref[i, 1]), origin, view_scale) for i in range(3)]

        pygame.draw.polygon(screen, (0, 110, 220), poly_orig, width=3)
        pygame.draw.polygon(screen, (220, 40, 40), poly_ref, width=3)

        screen.blit(font.render("Исходный треугольник", True, (0, 110, 220)), (20, 15))
        screen.blit(font.render("Отражённый относительно y = x", True, (220, 40, 40)), (20, 40))

        pygame.display.update()
        clock.tick(30)


if __name__ == "__main__":
    main()