import cv2
import math

from utils.curve import Curve


class Branch:

    def __init__(self):

        self.curve = Curve()

        self.color = (34, 85, 34)

        self.configs = [

            {"index": 24, "dir": -1, "length": 72, "curve": 42},
            {"index": 52, "dir":  1, "length": 66, "curve": 38},
            {"index": 82, "dir": -1, "length": 60, "curve": 34}

        ]

    def _direction(self, points):

        if len(points) < 2:
            return (0.0, -1.0)

        p1 = points[-2]
        p2 = points[-1]

        dx = p2[0] - p1[0]
        dy = p2[1] - p1[1]

        length = math.hypot(dx, dy)

        if length == 0:
            return (0.0, -1.0)

        return (dx / length, dy / length)

    def draw(self, frame, stem_points, growth):

        if len(stem_points) < 10:
            return frame, []

        branches = []

        for cfg in self.configs:

            index = cfg["index"]

            if index >= len(stem_points):
                continue

            start = stem_points[index]

            direction = cfg["dir"]

            branch_length = cfg["length"]

            control = (

                start[0] + direction * int(branch_length * 0.65),
                start[1] - cfg["curve"]

            )

            end = (

                start[0] + direction * branch_length,
                start[1] - branch_length

            )

            full_points = self.curve.quadratic(

                start,
                control,
                end,
                segments=45

            )

            local_growth = (len(stem_points) - index) / 25.0
            local_growth = max(0.0, min(local_growth, 1.0))

            visible = max(
                2,
                int(len(full_points) * local_growth)
            )

            visible = min(
                visible,
                len(full_points)
            )

            points = full_points[:visible]

            for i in range(len(points) - 1):

                thickness = max(
                    1,
                    int(4 - (3 * i / len(full_points)))
                )

                cv2.line(

                    frame,

                    points[i],
                    points[i + 1],

                    self.color,

                    thickness,

                    cv2.LINE_AA

                )

            leaf_slots = []

            # Better leaf positions
            for pos, side in zip([0.38, 0.82], [-1, 1]):

                idx = int(pos * (len(full_points) - 1))

                idx = max(
                    1,
                    min(idx, len(full_points) - 2)
                )

                tangent = (

                    full_points[idx + 1][0] - full_points[idx][0],
                    full_points[idx + 1][1] - full_points[idx][1]

                )

                leaf_slots.append({

                    "point": full_points[idx],

                    "tangent": tangent,

                    "side": side

                })

            bud_slot = {

                "point": points[-1],

                "direction": self._direction(points)

            }

            branches.append({

                "points": points,

                "full_points": full_points,

                "growth": local_growth,

                "leaf_slots": leaf_slots,

                "bud_slot": bud_slot,

                "direction": self._direction(points)

            })

        return frame, branches