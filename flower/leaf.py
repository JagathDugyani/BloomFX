import cv2
import math
import numpy as np

from utils.curve import Curve


class Leaf:

    def __init__(self):

        self.curve = Curve()

        self.color = (48, 120, 48)

    def _draw_leaf(self, frame, base, angle, scale):

        if scale <= 0.05:
            return

        x, y = base

        length = max(4, int(36 * scale))
        width = max(2, int(10 * scale))

        theta = math.radians(angle)

        ux = math.cos(theta)
        uy = math.sin(theta)

        px = -uy
        py = ux

        tip = (
            x + ux * length,
            y + uy * length
        )

        bend = int(7 * scale)

        left1 = (
            x + ux * (7 * scale) + px * width,
            y + uy * (7 * scale) + py * width
        )

        left2 = (
            x + ux * (22 * scale) +
            px * (width * 0.30) +
            px * bend,

            y + uy * (22 * scale) +
            py * (width * 0.30) +
            py * bend
        )

        right1 = (
            x + ux * (7 * scale) - px * width,
            y + uy * (7 * scale) - py * width
        )

        right2 = (
            x + ux * (22 * scale) -
            px * (width * 0.30) +
            px * bend,

            y + uy * (22 * scale) -
            py * (width * 0.30) +
            py * bend
        )

        left = self.curve.cubic(
            (x, y),
            left1,
            left2,
            tip,
            segments=35
        )

        right = self.curve.cubic(
            tip,
            right2,
            right1,
            (x, y),
            segments=35
        )

        contour = np.array(
            left + right[::-1],
            dtype=np.int32
        )

        cv2.fillPoly(
            frame,
            [contour],
            self.color,
            lineType=cv2.LINE_AA
        )

    def draw(self, frame, branches):

        for branch in branches:

            growth = branch["growth"]

            if growth < 0.20:
                continue

            scale = (growth - 0.20) / 0.80
            scale = max(0.0, min(scale, 1.0))

            for slot in branch["leaf_slots"]:

                point = slot["point"]
                tangent = slot["tangent"]
                side = slot["side"]

                tx, ty = tangent

                magnitude = math.hypot(tx, ty)

                if magnitude == 0:
                    continue

                branch_angle = math.degrees(
                    math.atan2(ty, tx)
                )

                if side < 0:
                    leaf_angle = branch_angle - 22
                else:
                    leaf_angle = branch_angle + 22

                # Keep leaves close to the branch
                attach = 2

                base = (
                    point[0] + (tx / magnitude) * attach,
                    point[1] + (ty / magnitude) * attach
                )

                self._draw_leaf(
                    frame,
                    base,
                    leaf_angle,
                    scale
                )

        return frame