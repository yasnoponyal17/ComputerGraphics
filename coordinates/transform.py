import math
import numpy as np


class Origin:
    def __init__(self, x0: int, y0: int):
        self.x0 = x0
        self.y0 = y0


class Unit:
    def __init__(self, pixels: int):
        self.pixels = pixels


class ReferenceFrame:
    def __init__(self, origin: Origin, unit_x: Unit, unit_y: Unit):
        self.O = origin
        self.UX = unit_x
        self.UY = unit_y


def get_x(rf: ReferenceFrame, x: float) -> int:
    return int(rf.O.x0 + rf.UX.pixels * x)


def get_y(rf: ReferenceFrame, y: float) -> int:
    return int(rf.O.y0 - rf.UY.pixels * y)


def get_length(unit_or_rf, dl: float) -> int:
    if isinstance(unit_or_rf, ReferenceFrame):
        pixels = unit_or_rf.UX.pixels
    else:
        pixels = unit_or_rf.pixels
    return int(pixels * dl)


def translation(dx: float, dy: float) -> np.matrix:
    return np.matrix([
        [1.0, 0.0, 0.0],
        [0.0, 1.0, 0.0],
        [dx,  dy,  1.0],
    ])


def scale(sx: float, sy: float) -> np.matrix:
    return np.matrix([
        [sx,  0.0, 0.0],
        [0.0, sy,  0.0],
        [0.0, 0.0, 1.0],
    ])


def rotation(angle: float) -> np.matrix:
    cs = math.cos(angle)
    sn = math.sin(angle)
    return np.matrix([
        [cs,  sn,  0.0],
        [-sn, cs,  0.0],
        [0.0, 0.0, 1.0],
    ])