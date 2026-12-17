import argparse

import pygame

from .env import SnakeEnv
from .snake import LEFT, RIGHT, STRAIGHT

KEY_TO_DIRECTION = {pygame.K_UP: 0, pygame.K_RIGHT: 1, pygame.K_DOWN: 2, pygame.K_LEFT: 3}


def to_action(current, desired):
    turn = (desired - current) % 4
    return {1: RIGHT, 3: LEFT}.get(turn, STRAIGHT)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--debug", action="store_true", help="wypisuj obserwację i nagrodę w każdym kroku")
    parser.add_argument("--shaping", action="store_true", help="włącz reward shaping")
    parser.add_argument("--level", type=int, default=1, help="poziom curriculum")
    args = parser.parse_args()

    env = SnakeEnv(render_mode="human", level=args.level, shaping=args.shaping)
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
        obs, reward, terminated, truncated, info = env.step(action)
        if args.debug:
            print(f"obs={obs}  nagroda={reward:+.4f}  zjedzony={info['eaten']}")
        if terminated or truncated:
            print(f"Koniec epizodu ({'kolizja' if terminated else 'przerwanie'}): {info}")
            env.reset()
    env.close()


if __name__ == "__main__":
    main()
