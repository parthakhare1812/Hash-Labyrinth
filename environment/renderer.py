import pygame

from config.settings import *


class Renderer:

    def __init__(self):

        pygame.init()

        self.screen = pygame.display.set_mode(
            (WIDTH, HEIGHT)
        )

    def draw(self, maze, agent_pos, goal):

        self.screen.fill((0, 0, 0))

        for y in range(GRID_SIZE):

            for x in range(GRID_SIZE):

                rect = pygame.Rect(

                    x * CELL_SIZE,
                    y * CELL_SIZE,

                    CELL_SIZE,
                    CELL_SIZE

                )

                if maze[y][x]["wall"]:

                    pygame.draw.rect(
                        self.screen,
                        (255, 0, 0),
                        rect
                    )

                else:

                    pygame.draw.rect(
                        self.screen,
                        (40, 40, 40),
                        rect
                    )

        ax, ay = agent_pos

        pygame.draw.rect(

            self.screen,
            (0, 255, 0),

            (

                ax * CELL_SIZE,
                ay * CELL_SIZE,

                CELL_SIZE,
                CELL_SIZE

            )

        )

        gx, gy = goal

        pygame.draw.rect(

            self.screen,
            (0, 0, 255),

            (

                gx * CELL_SIZE,
                gy * CELL_SIZE,

                CELL_SIZE,
                CELL_SIZE

            )

        )

        pygame.display.update()