import gymnasium as gym
from gymnasium import spaces

from .board import Board
from .config import FPS, GRID_SIZE, MAX_STEPS, MIN_LENGTH, STAGNATION_LIMIT
from .fruits import Fruits
from .snake import Snake


class SnakeEnv(gym.Env):
    metadata = {"render_modes": ["human"], "render_fps": FPS}

    def __init__(self, render_mode=None, level=1):
        self.board = Board(GRID_SIZE)
        self.action_space = spaces.Discrete(3)
        self.render_mode = render_mode
        self.level = level
        self.renderer = None

    def reset(self, seed=None, options=None):
        super().reset(seed=seed)
        center = GRID_SIZE // 2
        self.snake = Snake((center, center), direction=1, length=MIN_LENGTH)
        self.fruits = Fruits(self.np_random, special=self.level >= 1)
        self.fruits.update(self.board.free_cells(set(self.snake.body)))
        self.steps = 0
        self.steps_without_fruit = 0
        self.score = 0
        self.eaten = None
        if self.render_mode == "human":
            self.render()
        return self._get_obs(), self._get_info()

    def step(self, action):
        self.snake.turn(action)
        self.snake.move()
        self.steps += 1
        self.steps_without_fruit += 1
        self.eaten = None

        terminated = not self.board.in_bounds(self.snake.head) or self.snake.hits_itself()
        if not terminated:
            self.eaten = self.fruits.eat(self.snake.head)
            if self.eaten is not None:
                self.score += self.eaten.points
                self.snake.resize(self.eaten.growth)
                if self.eaten.points > 0:
                    self.steps_without_fruit = 0
            self.fruits.update(self.board.free_cells(set(self.snake.body)))
            terminated = len(self.snake.body) == GRID_SIZE * GRID_SIZE

        truncated = not terminated and (
            self.steps >= MAX_STEPS or self.steps_without_fruit >= STAGNATION_LIMIT
        )
        reward = 0.0

        if self.render_mode == "human":
            self.render()
        return self._get_obs(), reward, terminated, truncated, self._get_info()

    def render(self):
        if self.renderer is None:
            from .renderer import Renderer
            self.renderer = Renderer(GRID_SIZE)
        self.renderer.draw(self)

    def close(self):
        if self.renderer is not None:
            self.renderer.close()
            self.renderer = None

    def _get_obs(self):
        return None

    def _get_info(self):
        return {
            "score": self.score,
            "length": len(self.snake.body),
            "steps": self.steps,
            "eaten": self.eaten.name if self.eaten else None,
        }
