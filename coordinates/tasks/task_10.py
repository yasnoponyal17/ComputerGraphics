import sys
import numpy as np
import pygame
from pygame.locals import QUIT


def main():
    a = 60.0
    b = 80.0
    theta = np.linspace(0.0, 2.0 * np.pi, 400)

    r = b + 2.0 * a * np.cos(theta)
    x = r * np.cos(theta)
    y = r * np.sin(theta)

    origin_x, origin_y = 370, 270
    points = [(int(origin_x + xi), int(origin_y - yi)) for xi, yi in zip(x, y)]

    pygame.init()
    screen = pygame.display.set_mode((740, 540))
    pygame.display.set_caption("Задача 10: Улитка Паскаля")
    font = pygame.font.SysFont("Arial", 16)
    clock = pygame.time.Clock()

    while True:
        for event in pygame.event.get():
            if event.type == QUIT:
                pygame.quit()
                sys.exit()

        screen.fill((255, 255, 255))
        pygame.draw.line(screen, (200, 200, 200), (0, origin_y), (740, origin_y), 1)
        pygame.draw.line(screen, (200, 200, 200), (origin_x, 0), (origin_x, 540), 1)

        pygame.draw.lines(screen, (180, 30, 120), closed=True, points=points, width=3)
        screen.blit(font.render(f"r = {b:.0f} + 2*{a:.0f}*cos(theta)", True, (180, 30, 120)), (20, 15))

        pygame.display.update()
        clock.tick(30)


if __name__ == "__main__":
    main()