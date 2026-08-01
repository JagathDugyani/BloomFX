import cv2

from utils.curve import Curve


class Stem:

    def __init__(self):

        self.curve = Curve()

        self.color = (34, 85, 34)

        self.length = 220

        self.segments = 120

    def draw(self, frame, center, growth):

        if center is None:
            return frame, []

        if growth <= 0:
            return frame, []

        x, y = center

        # Stem starts beside the palm
        start = (
            x - 120,
            y + 80
        )

        # Curved control point
        control = (
            x - 180,
            y - 30
        )

        # Stem tip
        end = (
            x - 90,
            y - self.length
        )

        # Complete stem curve
        full_points = self.curve.quadratic(
            start,
            control,
            end,
            segments=self.segments
        )

        # Reveal stem gradually
        visible = max(
            2,
            min(
                len(full_points),
                int(len(full_points) * growth)
            )
        )

        points = full_points[:visible]

        # Draw only the visible portion
        for i in range(len(points) - 1):

            thickness = max(
                2,
                int(7 - (5 * i / (len(full_points) - 1)))
            )

            cv2.line(

                frame,

                points[i],
                points[i + 1],

                self.color,

                thickness,

                cv2.LINE_AA

            )

        return frame, points