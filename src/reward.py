from .board import manhattan
from .config import COLLISION_PENALTY, GAMMA, POINTS_PER_REWARD, SHAPING_LAMBDA, STEP_PENALTY


def potential(snake, fruits):
    target = fruits.nearest_positive(snake.head)
    return 0.0 if target is None else -SHAPING_LAMBDA * manhattan(snake.head, target.cell)


def compute_reward(eaten, collision, phi, next_phi, shaping):
    reward = STEP_PENALTY
    if eaten is not None:
        reward += eaten.points / POINTS_PER_REWARD
    if collision:
        reward += COLLISION_PENALTY
    if shaping:
        reward += GAMMA * next_phi - phi
    return reward
