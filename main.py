import cv2

from camera.camera import Camera
from tracker.hand_tracker import HandTracker
from gesture.gesture import GestureAnalyzer

from flower.stem import Stem
from flower.branch import Branch
from flower.leaf import Leaf
from flower.flower import Flower

from animation.growth import Growth
from animation.particles import ParticleSystem


camera = Camera()

tracker = HandTracker()

gesture = GestureAnalyzer()

stem = Stem()
branch = Branch()
leaf = Leaf()
flower = Flower()

growth = Growth()
particles = ParticleSystem()

cv2.namedWindow("BloomFX", cv2.WINDOW_NORMAL)
cv2.resizeWindow("BloomFX", 640, 480)

while True:

    frame = camera.read()

    if frame is None:
        break

    frame, center, hands = tracker.detect(frame)

    palm_detected = center is not None

    growth_value = growth.update(palm_detected)

    particles.update(center, growth_value)

    frame = particles.draw(frame)

    frame, stem_points = stem.draw(
        frame,
        center,
        growth_value
    )

    frame, branches = branch.draw(
        frame,
        stem_points,
        growth_value
    )

    frame = leaf.draw(
        frame,
        branches
    )

    if growth.complete():
        bloom = gesture.calculate_bloom(hands)
    else:
        bloom = 0.0

    frame = flower.draw(
        frame,
        branches,
        stem_points,
        growth_value,
        bloom
    )

    cv2.imshow("BloomFX", frame)

    key = cv2.waitKey(1) & 0xFF

    if key == ord("q"):
        break

camera.release()
cv2.destroyAllWindows()