import sys
import math as m
import numpy as np
import pygame
from pygame.locals import QUIT

import graphics as g
import transform as t


def main():
    origin = t.Origin(60, 450)
    unit_x = t.Unit(60)
    unit_y = t.Unit(60)
    rframe = t.ReferenceFrame(origin, unit_x, unit_y)

    drawer = g.Drawer(640, 500, 32, rframe)
    drawer.initialize("Square Funnel")

    # Оси координат (синие, как на образце)
    drawer.draw_axes(0.0, 9.0, 0.0, 7.2)

    # Исходный квадрат в однородных координатах
    L = np.matrix([
        [2.0, 0.5, 1.0],
        [8.0, 0.5, 1.0],
        [8.0, 6.5, 1.0],
        [2.0, 6.5, 1.0],
    ])

    # Центр квадрата (xc = 5.0, yc = 3.5)
    xc = float(np.mean(L[:, 0]))
    yc = float(np.mean(L[:, 1]))

    alpha = m.pi / 64.0
    sx, sy = 0.95, 0.95

    # Итоговая матрица преобразования: сдвиг к (0,0) -> масштаб -> поворот -> возврат
    transform_matrix = (
        t.translation(-xc, -yc)
        @ t.scale(sx, sy)
        @ t.rotation(alpha)
        @ t.translation(xc, yc)
    )

    iterations = 50
    for k in range(iterations):
        drawer.color = (0, 0, 0) if k == 0 else (220, 30, 30)
        drawer.draw_polygon(L, width=1)
        L = L @ transform_matrix

    # Красная точка в центре воронки, как на картинке-образце
    cx_px = t.get_x(rframe, xc)
    cy_px = t.get_y(rframe, yc)
    pygame.draw.circle(drawer.screen, (220, 30, 30), (cx_px, cy_px), 5)

    fps = 30
    clock = pygame.time.Clock()
    while True:
        for event in pygame.event.get():
            if event.type == QUIT:
                pygame.quit()
                sys.exit()
        clock.tick(fps)
        pygame.display.update()


if __name__ == "__main__":
    main()