import sys
import numpy as np
import pygame
from pygame.locals import QUIT


def to_screen(x: float, y: float, origin=(60, 460), scale=0.5):
    return int(origin[0] + x * scale), int(origin[1] - y * scale)


def main():
    L = np.array([
        [0.0, 100.0],
        [200.0, 300.0],
    ], dtype=float)

    T = np.array([
        [1.0, 2.0],
        [3.0, 1.0],
    ], dtype=float)

    L_new = L @ T

    mid_orig = L.mean(axis=0)
    mid_new = L_new.mean(axis=0)

    print("Исходный отрезок:\n", L)
    print("Преобразованный отрезок:\n", L_new)
    print(f"Середина исходного: ({mid_orig[0]:.1f}, {mid_orig[1]:.1f})")
    print(f"Середина нового:    ({mid_new[0]:.1f}, {mid_new[1]:.1f})")

    pygame.init()
    screen = pygame.display.set_mode((760, 520))
    pygame.display.set_caption("Задача 4: Середины исходного и нового отрезков")
    font = pygame.font.SysFont("Arial", 15)
    clock = pygame.time.Clock()

    origin = (60, 460)
    scale = 0.5

    while True:
        for event in pygame.event.get():
            if event.type == QUIT:
                pygame.quit()
                sys.exit()

        screen.fill((255, 255, 255))

        # Оси
        pygame.draw.line(screen, (190, 190, 190), (0, origin[1]), (760, origin[1]), 1)
        pygame.draw.line(screen, (190, 190, 190), (origin[0], 0), (origin[0], 520), 1)

        # Исходный отрезок
        a1 = to_screen(L[0, 0], L[0, 1], origin, scale)
        a2 = to_screen(L[1, 0], L[1, 1], origin, scale)
        pygame.draw.line(screen, (0, 110, 220), a1, a2, 3)

        # Преобразованный отрезок
        b1 = to_screen(L_new[0, 0], L_new[0, 1], origin, scale)
        b2 = to_screen(L_new[1, 0], L_new[1, 1], origin, scale)
        pygame.draw.line(screen, (220, 40, 40), b1, b2, 3)

        # Середины и соединяющий отрезок
        m1 = to_screen(mid_orig[0], mid_orig[1], origin, scale)
        m2 = to_screen(mid_new[0], mid_new[1], origin, scale)
        pygame.draw.line(screen, (0, 150, 70), m1, m2, 2)
        pygame.draw.circle(screen, (0, 110, 220), m1, 6)
        pygame.draw.circle(screen, (220, 40, 40), m2, 6)

        screen.blit(font.render("Исходный отрезок", True, (0, 110, 220)), (20, 15))
        screen.blit(font.render("Преобразованный отрезок", True, (220, 40, 40)), (20, 38))
        screen.blit(font.render("Отрезок между серединами", True, (0, 150, 70)), (20, 61))

        pygame.display.update()
        clock.tick(30)


if __name__ == "__main__":
    main()