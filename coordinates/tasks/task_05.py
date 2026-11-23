import sys
import numpy as np
import pygame
from pygame.locals import QUIT


def to_screen(x: float, y: float, origin=(60, 490), scale=0.5):
    return int(origin[0] + x * scale), int(origin[1] - y * scale)


def calc_slope(p1, p2) -> float:
    return float((p2[1] - p1[1]) / (p2[0] - p1[0]))


def main():
    L = np.array([
        [50.0, 100.0],
        [250.0, 200.0],
        [50.0, 200.0],
        [250.0, 300.0],
    ], dtype=float)

    T = np.array([
        [1.0, 2.0],
        [3.0, 1.0],
    ], dtype=float)

    L_new = L @ T

    k1_orig = calc_slope(L[0], L[1])
    k2_orig = calc_slope(L[2], L[3])
    k1_new = calc_slope(L_new[0], L_new[1])
    k2_new = calc_slope(L_new[2], L_new[3])

    print(f"Начальные наклоны: k1 = {k1_orig:.3f}, k2 = {k2_orig:.3f}")
    print(f"Конечные наклоны:  k1* = {k1_new:.3f}, k2* = {k2_new:.3f}")

    pygame.init()
    screen = pygame.display.set_mode((780, 540))
    pygame.display.set_caption("Задача 5: Параллельные отрезки и наклоны")
    font = pygame.font.SysFont("Arial", 16)
    clock = pygame.time.Clock()

    origin = (60, 490)
    scale = 0.5

    while True:
        for event in pygame.event.get():
            if event.type == QUIT:
                pygame.quit()
                sys.exit()

        screen.fill((255, 255, 255))

        pygame.draw.line(screen, (190, 190, 190), (0, origin[1]), (780, origin[1]), 1)
        pygame.draw.line(screen, (190, 190, 190), (origin[0], 0), (origin[0], 540), 1)

        # Исходные параллельные отрезки
        for i in (0, 2):
            p1 = to_screen(L[i, 0], L[i, 1], origin, scale)
            p2 = to_screen(L[i + 1, 0], L[i + 1, 1], origin, scale)
            pygame.draw.line(screen, (0, 110, 220), p1, p2, 3)

        # Преобразованные параллельные отрезки
        for i in (0, 2):
            p1 = to_screen(L_new[i, 0], L_new[i, 1], origin, scale)
            p2 = to_screen(L_new[i + 1, 0], L_new[i + 1, 1], origin, scale)
            pygame.draw.line(screen, (220, 40, 40), p1, p2, 3)

        screen.blit(
            font.render(f"Исходные (синие): k1 = {k1_orig:.2f}, k2 = {k2_orig:.2f}", True, (0, 110, 220)),
            (20, 15),
        )
        screen.blit(
            font.render(f"Преобразованные (красные): k1* = {k1_new:.2f}, k2* = {k2_new:.2f}", True, (220, 40, 40)),
            (20, 40),
        )

        pygame.display.update()
        clock.tick(30)


if __name__ == "__main__":
    main()