import cv2
import math
import numpy as np

from utils.curve import Curve


class Petal:

    def __init__(self):

        self.curve = Curve()

    def draw(
        self,
        frame,
        center,
        angle,
        length=28,
        width=10,
        color=(205, 105, 225)
    ):

        x, y = center

        theta = math.radians(angle)

        ux = math.cos(theta)
        uy = math.sin(theta)

        px = -uy
        py = ux

        base = (x, y)

        tip = (
            x + ux * length,
            y + uy * length
        )

        left1 = (
            x + ux * 6 + px * width,
            y + uy * 6 + py * width
        )

        left2 = (
            x + ux * 20 + px * (width * 0.45),
            y + uy * 20 + py * (width * 0.45)
        )

        right1 = (
            x + ux * 6 - px * width,
            y + uy * 6 - py * width
        )

        right2 = (
            x + ux * 20 - px * (width * 0.45),
            y + uy * 20 - py * (width * 0.45)
        )

        left = self.curve.cubic(
            base,
            left1,
            left2,
            tip,
            segments=40
        )

        right = self.curve.cubic(
            tip,
            right2,
            right1,
            base,
            segments=40
        )

        contour = np.array(
            left + right[::-1],
            dtype=np.int32
        )

        cv2.fillPoly(
            frame,
            [contour],
            color,
            lineType=cv2.LINE_AA
        )

        cv2.polylines(
            frame,
            [contour],
            True,
            (
                max(color[0] - 35, 0),
                max(color[1] - 35, 0),
                max(color[2] - 35, 0),
            ),
            1,
            cv2.LINE_AA
        )

        cv2.line(
            frame,
            (int(base[0]), int(base[1])),
            (int(tip[0]), int(tip[1])),
            (
                max(color[0] - 55, 0),
                max(color[1] - 55, 0),
                max(color[2] - 55, 0),
            ),
            1,
            cv2.LINE_AA
        )