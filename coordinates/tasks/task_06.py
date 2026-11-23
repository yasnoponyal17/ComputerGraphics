import sys
import numpy as np
import pygame
from pygame.locals import QUIT


def to_screen(x: float, y: float, origin=(320, 480), view_scale=0.32):
    return int(origin[0] + x * view_scale), int(origin[1] - y * view_scale)


def main():
    # Оригинальная матрица L остаётся без изменений
    L = np.array([
        [-0.5, 1.5],
        [3.0, -2.0],
        [-1.0, -1.0],
        [3.0, 5.0 / 3.0],
    ], dtype=float)

    T = np.array([
        [1.0, 2.0],
        [1.0, -3.0],
    ], dtype=float)

    # Искусственно умножаем на 100 перед преобразованием, сохраняя L нетронутой
    L_scaled = L * 100.0
    L_new = L_scaled @ T

    print("Оригинальная L:\n", L)
    print("Масштабированная (L * 100):\n", L_scaled)
    print("Преобразованная ((L * 100) @ T):\n", L_new)

    pygame.init()
    screen = pygame.display.set_mode((760, 720))
    pygame.display.set_caption("Задача 6: Пересекающиеся отрезки")
    font = pygame.font.SysFont("Arial", 16)
    clock = pygame.time.Clock()

    origin = (320, 480)
    view_scale = 0.32

    while True:
        for event in pygame.event.get():
            if event.type == QUIT:
                pygame.quit()
                sys.exit()

        screen.fill((255, 255, 255))

        # Оси координат
        pygame.draw.line(screen, (190, 190, 190), (0, origin[1]), (760, origin[1]), 1)
        pygame.draw.line(screen, (190, 190, 190), (origin[0], 0), (origin[0], 720), 1)

        # Исходные отрезки (L * 100)
        for i in (0, 2):
            p1 = to_screen(L_scaled[i, 0], L_scaled[i, 1], origin, view_scale)
            p2 = to_screen(L_scaled[i + 1, 0], L_scaled[i + 1, 1], origin, view_scale)
            pygame.draw.line(screen, (0, 110, 220), p1, p2, 3)

        # Преобразованные отрезки
        for i in (0, 2):
            p1 = to_screen(L_new[i, 0], L_new[i, 1], origin, view_scale)
            p2 = to_screen(L_new[i + 1, 0], L_new[i + 1, 1], origin, view_scale)
            pygame.draw.line(screen, (220, 40, 40), p1, p2, 3)

        screen.blit(font.render("Исходные отрезки (L * 100)", True, (0, 110, 220)), (20, 15))
        screen.blit(font.render("Преобразованные отрезки ((L * 100) @ T)", True, (220, 40, 40)), (20, 40))

        pygame.display.update()
        clock.tick(30)


if __name__ == "__main__":
    main()