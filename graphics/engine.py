import pygame


class GraphicsEngine:

    def __init__(self):

        pygame.init()

        self.width = 1280
        self.height = 720

        self.screen = pygame.display.set_mode(
            (self.width, self.height)
        )

        pygame.display.set_caption("BloomFX")

        self.clock = pygame.time.Clock()

    def begin_frame(self):

        self.screen.fill((0, 0, 0))

    def end_frame(self):

        pygame.display.flip()

        self.clock.tick(60)

    def running(self):

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                return False

        return True