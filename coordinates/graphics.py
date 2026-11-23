import pygame
import numpy as np
from transform import ReferenceFrame, get_x, get_y


class Drawer:
    def __init__(self, res_x: int, res_y: int, color_depth: int, rf: ReferenceFrame):
        self.res_x = res_x
        self.res_y = res_y
        self.color_depth = color_depth
        self.rf = rf
        self._color = (0, 0, 0)
        self.screen = None
        self.font = None

    def initialize(self, caption: str):
        pygame.init()
        self.screen = pygame.display.set_mode((self.res_x, self.res_y), 0, self.color_depth)
        pygame.display.set_caption(caption)
        self.screen.fill((255, 255, 255))
        self.font = pygame.font.SysFont("Arial", 16)

    @property
    def color(self):
        return self._color

    @color.setter
    def color(self, color: tuple):
        self._color = color

    def draw_text(self, x: float, y: float, text: str):
        ix = get_x(self.rf, x)
        iy = get_y(self.rf, y)
        surface = self.font.render(text, True, self._color)
        self.screen.blit(surface, (ix, iy))

    def draw_line(self, x1: float, y1: float, x2: float, y2: float, width: int = 1):
        ix1 = get_x(self.rf, x1)
        iy1 = get_y(self.rf, y1)
        ix2 = get_x(self.rf, x2)
        iy2 = get_y(self.rf, y2)
        pygame.draw.line(self.screen, self._color, (ix1, iy1), (ix2, iy2), width)

    def draw_polygon(self, points: np.matrix, width: int = 1):
        pixel_points = []
        n = points.shape[0]
        for i in range(n):
            x = float(points[i, 0])
            y = float(points[i, 1])
            pixel_points.append((get_x(self.rf, x), get_y(self.rf, y)))
        pygame.draw.polygon(self.screen, self._color, pixel_points, width)

    def draw_axes(self, x_min: float, x_max: float, y_min: float, y_max: float):
        original_color = self.color
        self.color = (0, 0, 255)
        self.draw_line(x_min, 0.0, x_max, 0.0, 1)
        self.draw_line(0.0, y_min, 0.0, y_max, 1)
        self.draw_text(-0.25, -0.05, "O")
        self.color = original_color