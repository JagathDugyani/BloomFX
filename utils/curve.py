import numpy as np


class Curve:

    def quadratic(self, p0, p1, p2, segments=60):

        points = []

        for t in np.linspace(0, 1, segments):

            x = (
                (1 - t) ** 2 * p0[0]
                + 2 * (1 - t) * t * p1[0]
                + t ** 2 * p2[0]
            )

            y = (
                (1 - t) ** 2 * p0[1]
                + 2 * (1 - t) * t * p1[1]
                + t ** 2 * p2[1]
            )

            points.append((int(x), int(y)))

        return points


    def cubic(self, p0, p1, p2, p3, segments=80):

        points = []

        for t in np.linspace(0, 1, segments):

            x = (
                ((1 - t) ** 3) * p0[0]
                + 3 * ((1 - t) ** 2) * t * p1[0]
                + 3 * (1 - t) * (t ** 2) * p2[0]
                + (t ** 3) * p3[0]
            )

            y = (
                ((1 - t) ** 3) * p0[1]
                + 3 * ((1 - t) ** 2) * t * p1[1]
                + 3 * (1 - t) * (t ** 2) * p2[1]
                + (t ** 3) * p3[1]
            )

            points.append((int(x), int(y)))

        return points