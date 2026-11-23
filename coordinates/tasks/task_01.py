import sys
import numpy as np
import pygame
from pygame.locals import QUIT


def to_screen(x: float, y: float, origin=(120, 420), scale=25):
    sx = int(origin[0] + x * scale)
    sy = int(origin[1] - y * scale)
    return sx, sy


def main():
    raw = input("Введите координаты точки через пробел (x y), например 2 1: ").strip().split()
    if len(raw) == 2:
        x, y = float(raw[0]), float(raw[1])
    else:
        x, y = 2.0, 1.0
        print("Используются значения по умолчанию: x=2.0, y=1.0")

    point = np.array([[x, y]], dtype=float)
    T = np.array([[1.0, 3.0], [4.0, 1.0]], dtype=float)
    transformed = point @ T

    nx, ny = float(transformed[0, 0]), float(transformed[0, 1])
    print(f"Исходная точка: ({x:.2f}, {y:.2f})")
    print(f"Новая точка:    ({nx:.2f}, {ny:.2f})")

    pygame.init()
    screen = pygame.display.set_mode((700, 500))
    pygame.display.set_caption("Задача 1: Точка и матричное преобразование")
    font = pygame.font.SysFont("Arial", 16)
    clock = pygame.time.Clock()

    origin = (120, 420)
    scale = 25

    while True:
        for event in pygame.event.get():
            if event.type == QUIT:
                pygame.quit()
                sys.exit()

        screen.fill((255, 255, 255))

        # Оси координат
        pygame.draw.line(screen, (180, 180, 180), (0, origin[1]), (700, origin[1]), 1)
        pygame.draw.line(screen, (180, 180, 180), (origin[0], 0), (origin[0], 500), 1)

        p1 = to_screen(x, y, origin, scale)
        p2 = to_screen(nx, ny, origin, scale)

        pygame.draw.circle(screen, (0, 120, 220), p1, 7)
        screen.blit(font.render(f"Исходная ({x:.1f}, {y:.1f})", True, (0, 120, 220)), (p1[0] + 10, p1[1] - 10))

        pygame.draw.circle(screen, (220, 40, 40), p2, 7)
        screen.blit(font.render(f"Новая ({nx:.1f}, {ny:.1f})", True, (220, 40, 40)), (p2[0] + 10, p2[1] - 10))

        pygame.display.update()
        clock.tick(30)


if __name__ == "__main__":
    main()