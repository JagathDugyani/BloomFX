from cvzone.HandTrackingModule import HandDetector


class HandTracker:

    def __init__(self):
        self.detector = HandDetector(
            detectionCon=0.7,
            maxHands=1
        )

    def detect(self, frame):

        hands, _ = self.detector.findHands(
            frame,
            draw=False
        )

        center = None

        if hands:
            center = hands[0]["center"]

        return frame, center, hands