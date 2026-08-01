import cv2

from flower.petal import Petal


class Bud:

    def __init__(self):

        self.petal = Petal()

        self.outer = (185, 95, 225)
        self.inner = (225, 155, 245)

        self.green = (45, 110, 45)
        self.dark_green = (30, 80, 30)

    def draw(self, frame, branches, bloom):

        for branch in branches:

            slot = branch["bud_slot"]

            x, y = slot["point"]

            # small stem
            cv2.line(
                frame,
                (x, y + 8),
                (x, y),
                self.green,
                2,
                cv2.LINE_AA
            )

            # calyx (green cup)
            cv2.ellipse(
                frame,
                (x, y),
                (6, 3),
                0,
                0,
                180,
                self.dark_green,
                -1,
                cv2.LINE_AA
            )

            base = (x, y - 1)

            # Back left
            self.petal.draw(
                frame,
                base,
                angle=-102,
                length=20,
                width=6,
                color=self.outer
            )

            # Back right
            self.petal.draw(
                frame,
                base,
                angle=-78,
                length=20,
                width=6,
                color=self.outer
            )

            # Center
            self.petal.draw(
                frame,
                (x, y - 2),
                angle=-90,
                length=24,
                width=7,
                color=self.inner
            )

            # Front left
            self.petal.draw(
                frame,
                (x - 1, y),
                angle=-95,
                length=18,
                width=5,
                color=self.outer
            )

            # Front right
            self.petal.draw(
                frame,
                (x + 1, y),
                angle=-85,
                length=18,
                width=5,
                color=self.outer
            )

        return frame