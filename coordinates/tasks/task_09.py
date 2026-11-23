import sys
import numpy as np
import pygame
from pygame.locals import QUIT


def to_screen(x: float, y: float, origin=(120, 450), scale=35):
    return int(origin[0] + x * scale), int(origin[1] - y * scale)


def main():
    L = np.array([
        [5.0, 1.0],
        [5.0, 2.0],
        [3.0, 2.0],
    ], dtype=float)

    T = np.array([
        [2.0, 0.0],
        [0.0, 2.0],
    ], dtype=float)

    L_scaled = L @ T

    print("Исходный треугольник:\n", L)
    print("Масштабированный треугольник:\n", L_scaled)

    pygame.init()
    screen = pygame.display.set_mode((740, 520))
    pygame.display.set_caption("Задача 9: Масштабирование треугольника")
    font = pygame.font.SysFont("Arial", 16)
    clock = pygame.time.Clock()

    origin = (120, 450)
    scale = 35

    while True:
        for event in pygame.event.get():
            if event.type == QUIT:
                pygame.quit()
                sys.exit()

        screen.fill((255, 255, 255))
        pygame.draw.line(screen, (190, 190, 190), (0, origin[1]), (740, origin[1]), 1)
        pygame.draw.line(screen, (190, 190, 190), (origin[0], 0), (origin[0], 520), 1)

        poly_orig = [to_screen(float(L[i, 0]), float(L[i, 1]), origin, scale) for i in range(3)]
        poly_scaled = [to_screen(float(L_scaled[i, 0]), float(L_scaled[i, 1]), origin, scale) for i in range(3)]

        pygame.draw.polygon(screen, (0, 110, 220), poly_orig, width=3)
        pygame.draw.polygon(screen, (220, 40, 40), poly_scaled, width=3)

        screen.blit(font.render("Исходный (синий)", True, (0, 110, 220)), (20, 15))
        screen.blit(font.render("Масштабированный x2 (красный)", True, (220, 40, 40)), (20, 40))

        pygame.display.update()
        clock.tick(30)


if __name__ == "__main__":
    main()