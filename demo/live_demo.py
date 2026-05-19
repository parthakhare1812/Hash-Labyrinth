import sys
import os

sys.path.append(
    os.path.abspath(
        os.path.join(os.path.dirname(__file__), "..")
    )
)

import pygame
import random

from environment.hash_maze import HashMazeEnv
from environment.renderer import Renderer

from config.settings import FPS, WIDTH, HEIGHT


pygame.init()

pygame.display.set_caption(
    "Hash Labyrinth : Procedural Predation"
)

font = pygame.font.SysFont(
    "consolas",
    18
)

big_font = pygame.font.SysFont(
    "consolas",
    28
)

env = HashMazeEnv()

renderer = Renderer()

clock = pygame.time.Clock()

running = True

auto_mode = False

game_over = False

total_steps = 0

survival_score = 0


def draw_ui():

    info_1 = font.render(
        f"Steps : {total_steps}",
        True,
        (0, 255, 255)
    )

    info_2 = font.render(
        f"Score : {survival_score}",
        True,
        (0, 255, 0)
    )

    info_3 = font.render(
        f"Mode : {'AUTO AI' if auto_mode else 'MANUAL'}",
        True,
        (255, 255, 0)
    )

    controls = font.render(
        "Arrow Keys Move | SPACE Toggle AI | R Restart",
        True,
        (255, 255, 255)
    )

    renderer.screen.blit(info_1, (10, 10))
    renderer.screen.blit(info_2, (10, 35))
    renderer.screen.blit(info_3, (10, 60))
    renderer.screen.blit(controls, (10, HEIGHT - 30))


def draw_game_over():

    overlay = pygame.Surface((WIDTH, HEIGHT))

    overlay.set_alpha(180)

    overlay.fill((0, 0, 0))

    renderer.screen.blit(overlay, (0, 0))

    text = big_font.render(
        "AGENT TERMINATED",
        True,
        (255, 0, 0)
    )

    sub = font.render(
        "Press R to Restart",
        True,
        (255, 255, 255)
    )

    renderer.screen.blit(
        text,
        (
            WIDTH // 2 - text.get_width() // 2,
            HEIGHT // 2 - 40
        )
    )

    renderer.screen.blit(
        sub,
        (
            WIDTH // 2 - sub.get_width() // 2,
            HEIGHT // 2 + 10
        )
    )


while running:

    clock.tick(FPS)

    action = None

    for event in pygame.event.get():

        if event.type == pygame.QUIT:

            running = False

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_SPACE:

                auto_mode = not auto_mode

            if event.key == pygame.K_r:

                env.reset()

                total_steps = 0

                survival_score = 0

                game_over = False

    keys = pygame.key.get_pressed()

    if not game_over:

        if auto_mode:

            action = random.randint(0, 3)

        else:

            if keys[pygame.K_UP]:
                action = 0

            elif keys[pygame.K_DOWN]:
                action = 1

            elif keys[pygame.K_LEFT]:
                action = 2

            elif keys[pygame.K_RIGHT]:
                action = 3

        if action is not None:

            state, reward, done = env.step(action)

            total_steps += 1

            survival_score += reward

            if done:

                game_over = True

    renderer.draw(

        env.maze,
        env.agent_pos,
        env.goal

    )

    draw_ui()

    if game_over:

        draw_game_over()

    pygame.display.update()

pygame.quit()