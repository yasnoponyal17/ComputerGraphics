import sys
import numpy as np
import pygame
from pygame.locals import QUIT


def to_screen(x: float, y: float, origin=(380, 320), view_scale=0.35):
    return int(origin[0] + x * view_scale), int(origin[1] - y * view_scale)


def main():
    L = np.array([
        [3.0, -1.0],
        [4.0, 1.0],
        [2.0, 1.0],
    ], dtype=float)

    T = np.array([
        [0.0, 1.0],
        [-1.0, 0.0],
    ], dtype=float)

    L_px = L * 100.0
    L_rot = L_px @ T

    print("Исходный L:\n", L)
    print("L * 100:\n", L_px)
    print("После поворота ((L * 100) @ T):\n", L_rot)

    pygame.init()
    screen = pygame.display.set_mode((760, 560))
    pygame.display.set_caption("Задача 7: Поворот треугольника")
    font = pygame.font.SysFont("Arial", 16)
    clock = pygame.time.Clock()

    origin = (380, 300)
    view_scale = 0.35

    while True:
        for event in pygame.event.get():
            if event.type == QUIT:
                pygame.quit()
                sys.exit()

        screen.fill((255, 255, 255))
        pygame.draw.line(screen, (190, 190, 190), (0, origin[1]), (760, origin[1]), 1)
        pygame.draw.line(screen, (190, 190, 190), (origin[0], 0), (origin[0], 560), 1)

        poly_orig = [to_screen(float(L_px[i, 0]), float(L_px[i, 1]), origin, view_scale) for i in range(3)]
        poly_rot = [to_screen(float(L_rot[i, 0]), float(L_rot[i, 1]), origin, view_scale) for i in range(3)]

        pygame.draw.polygon(screen, (0, 110, 220), poly_orig, width=3)
        pygame.draw.polygon(screen, (220, 40, 40), poly_rot, width=3)

        screen.blit(font.render("Исходный (L * 100)", True, (0, 110, 220)), (20, 15))
        screen.blit(font.render("Преобразованный ((L * 100) @ T)", True, (220, 40, 40)), (20, 40))

        pygame.display.update()
        clock.tick(30)


if __name__ == "__main__":
    main()