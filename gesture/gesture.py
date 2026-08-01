import math


class GestureAnalyzer:

    def __init__(self):
        self.min_distance = 25
        self.max_distance = 180

    def calculate_bloom(self, hands):

        if not hands:
            return 0.0

        hand = hands[0]

        lm = hand["lmList"]

        thumb_tip = lm[4]
        index_tip = lm[8]

        x1, y1 = thumb_tip[0], thumb_tip[1]
        x2, y2 = index_tip[0], index_tip[1]

        distance = math.hypot(x2 - x1, y2 - y1)

        bloom = (distance - self.min_distance) / (
            self.max_distance - self.min_distance
        )

        bloom = max(0.0, min(1.0, bloom))

        return bloom