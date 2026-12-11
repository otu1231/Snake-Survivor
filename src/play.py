import pygame

from .env import SnakeEnv
from .snake import LEFT, RIGHT, STRAIGHT

KEY_TO_DIRECTION = {pygame.K_UP: 0, pygame.K_RIGHT: 1, pygame.K_DOWN: 2, pygame.K_LEFT: 3}


def to_action(current, desired):
    turn = (desired - current) % 4
    return {1: RIGHT, 3: LEFT}.get(turn, STRAIGHT)


def main():
    env = SnakeEnv(render_mode="human")
    env.reset()
    running = True
    while running:
        action = STRAIGHT
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN and event.key in KEY_TO_DIRECTION:
                action = to_action(env.snake.direction, KEY_TO_DIRECTION[event.key])
        if not running:
            break
        _, _, terminated, truncated, info = env.step(action)
        if terminated or truncated:
            print(f"Koniec epizodu ({'kolizja' if terminated else 'przerwanie'}): {info}")
            env.reset()
    env.close()


if __name__ == "__main__":
    main()
