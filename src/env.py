import gymnasium as gym
from gymnasium import spaces

from .board import Board
from .config import FPS, GRID_SIZE, MAX_STEPS, MIN_LENGTH, STAGNATION_LIMIT
from .fruits import Fruits
from .observation import COMPACT_SPACE, compact_observation
from .reward import compute_reward, potential
from .snake import Snake


class SnakeEnv(gym.Env):
    metadata = {"render_modes": ["human"], "render_fps": FPS}

    def __init__(self, render_mode=None, level=1, shaping=False):
        self.board = Board(GRID_SIZE)
        self.action_space = spaces.Discrete(3)
        self.observation_space = COMPACT_SPACE
        self.render_mode = render_mode
        self.level = level
        self.shaping = shaping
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
        self.phi = potential(self.snake, self.fruits)
        if self.render_mode == "human":
            self.render()
        return self._get_obs(), self._get_info()

    def step(self, action):
        self.snake.turn(action)
        self.snake.move()
        self.steps += 1
        self.steps_without_fruit += 1
        self.eaten = None

        collision = not self.board.in_bounds(self.snake.head) or self.snake.hits_itself()
        if not collision:
            self.eaten = self.fruits.eat(self.snake.head)
            if self.eaten is not None:
                self.score += self.eaten.points
                self.snake.resize(self.eaten.growth)
                if self.eaten.points > 0:
                    self.steps_without_fruit = 0
            self.fruits.update(self.board.free_cells(set(self.snake.body)))

        terminated = collision or len(self.snake.body) == GRID_SIZE * GRID_SIZE
        truncated = not terminated and (
            self.steps >= MAX_STEPS or self.steps_without_fruit >= STAGNATION_LIMIT
        )
        next_phi = 0.0 if terminated else potential(self.snake, self.fruits)
        reward = compute_reward(self.eaten, collision, self.phi, next_phi, self.shaping)
        self.phi = next_phi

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
        return compact_observation(self.board, self.snake, self.fruits)

    def _get_info(self):
        return {
            "score": self.score,
            "length": len(self.snake.body),
            "steps": self.steps,
            "eaten": self.eaten.name if self.eaten else None,
        }
