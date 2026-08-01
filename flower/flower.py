import math

from flower.petal import Petal


class Flower:

    def __init__(self):

        self.petal = Petal()

        self.outer = (170, 70, 210)
        self.inner = (220, 130, 245)

    def draw(self, frame, branches, stem_points, growth, bloom):

        # Branch Flowers
        for branch in branches:

            branch_growth = branch["growth"]

            if branch_growth < 0.45:
                continue

            flower_scale = (branch_growth - 0.45) / 0.55
            flower_scale = max(0.0, min(flower_scale, 1.0))

            slot = branch["bud_slot"]

            cx, cy = slot["point"]

            dx, dy = slot["direction"]

            angle = math.degrees(
                math.atan2(dy, dx)
            )

            length = math.hypot(dx, dy)

            if length != 0:
                dx /= length
                dy /= length

            # Keep flower close to branch tip
            cx += int(dx * 3)
            cy += int(dy * 3)

            px = -dy
            py = dx

            spread = bloom * 42 if flower_scale >= 0.99 else 0

            petals = [

                (-spread,      -5, self.outer, 34, 11),
                (-spread / 2,  -2, self.inner, 36, 12),
                (0,             0, self.inner, 40, 14),
                ( spread / 2,   2, self.inner, 36, 12),
                ( spread,        5, self.outer, 34, 11)

            ]

            for offset, shift, color, petal_length, petal_width in petals:

                bx = cx + px * shift
                by = cy + py * shift

                self.petal.draw(

                    frame,

                    center=(
                        int(bx),
                        int(by)
                    ),

                    angle=angle + offset,

                    length=max(
                        4,
                        int(petal_length * flower_scale)
                    ),

                    width=max(
                        2,
                        int(petal_width * flower_scale)
                    ),

                    color=color

                )

        # Stem Flower
        if len(stem_points) > 2:

            stem_scale = max(0.0, min(growth, 1.0))

            cx, cy = stem_points[-1]

            dx = stem_points[-1][0] - stem_points[-2][0]
            dy = stem_points[-1][1] - stem_points[-2][1]

            angle = math.degrees(
                math.atan2(dy, dx)
            )

            length = math.hypot(dx, dy)

            if length != 0:
                dx /= length
                dy /= length

            # Keep flower almost on the stem tip
            cx += int(dx * 2)
            cy += int(dy * 2)

            px = -dy
            py = dx

            spread = bloom * 42 if stem_scale >= 0.99 else 0

            petals = [

                (-spread,      -5, self.outer, 34, 11),
                (-spread / 2,  -2, self.inner, 36, 12),
                (0,             0, self.inner, 40, 14),
                ( spread / 2,   2, self.inner, 36, 12),
                ( spread,        5, self.outer, 34, 11)

            ]

            for offset, shift, color, petal_length, petal_width in petals:

                bx = cx + px * shift
                by = cy + py * shift

                self.petal.draw(

                    frame,

                    center=(
                        int(bx),
                        int(by)
                    ),

                    angle=angle + offset,

                    length=max(
                        4,
                        int(petal_length * stem_scale * 0.9)
                    ),

                    width=max(
                        2,
                        int(petal_width * stem_scale * 0.9)
                    ),

                    color=color

                )

        return frame