import time


class Growth:

    def __init__(self):

        self.progress = 0.0

        self.speed = 0.015          # Growth speed

        self.reset_delay = 0.75     # Wait before shrinking

        self.last_seen = time.time()

    def update(self, palm_detected):

        now = time.time()

        if palm_detected:

            self.last_seen = now

            if self.progress < 1.0:

                self.progress += self.speed

                if self.progress > 1.0:
                    self.progress = 1.0

        else:

            if now - self.last_seen > self.reset_delay:

                self.progress -= self.speed * 2

                if self.progress < 0.0:
                    self.progress = 0.0

        return self.value()

    def value(self):

        """
        Smoothstep easing.
        Makes growth start and end smoothly.
        """

        t = self.progress

        return t * t * (3 - 2 * t)

    def complete(self):

        return self.progress >= 0.995

    def reset(self):

        self.progress = 0.0