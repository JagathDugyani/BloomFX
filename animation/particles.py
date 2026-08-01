import cv2
import random
import math


class Particle:

    def __init__(self, center):

        cx, cy = center

        # Spawn below the palm
        self.x = cx + random.randint(-80, 80)
        self.y = cy + random.randint(80, 180)

        self.angle = random.uniform(0, math.pi * 2)

        self.speed = random.uniform(1.5, 3.0)

        self.life = random.randint(40, 70)

        self.max_life = self.life

        self.radius = random.uniform(1.5, 3.5)

        self.color = (

            random.randint(90, 140),
            random.randint(190, 255),
            random.randint(90, 140)

        )

    def update(self):

        self.angle += 0.08

        self.x += math.sin(self.angle) * 0.6

        self.y -= self.speed

        self.life -= 1

    def draw(self, frame):

        if self.life <= 0:
            return

        alpha = self.life / self.max_life

        radius = max(
            1,
            int(self.radius * alpha)
        )

        cv2.circle(

            frame,

            (
                int(self.x),
                int(self.y)
            ),

            radius,

            self.color,

            -1,

            cv2.LINE_AA

        )

    def alive(self):

        return self.life > 0


class ParticleSystem:

    def __init__(self):

        self.particles = []

        self.max_particles = 45

    def update(self, center, growth):

        if center is not None and growth < 1.0:

            while len(self.particles) < self.max_particles:

                self.particles.append(
                    Particle(center)
                )

        for particle in self.particles:

            particle.update()

        self.particles = [

            p for p in self.particles
            if p.alive()

        ]

    def draw(self, frame):

        for particle in self.particles:

            particle.draw(frame)

        return frame

    def clear(self):

        self.particles.clear()