import numpy as np
from gymnasium import spaces

from .fruits import POSITIVE
from .snake import DIRECTIONS

# Reprezentacja A: zagrożenie (przód, lewo, prawo), przeszkoda dynamiczna w pobliżu,
# znak składowej wzdłużnej i poprzecznej wektora do celu, typ celu.
COMPACT_SPACE = spaces.MultiDiscrete([2, 2, 2, 2, 3, 3, 3])


def compact_observation(board, snake, fruits):
    hx, hy = snake.head
    forward = DIRECTIONS[snake.direction]
    left = DIRECTIONS[(snake.direction - 1) % 4]
    right = DIRECTIONS[(snake.direction + 1) % 4]

    blocked = snake.blocking_cells()
    danger = []
    for dx, dy in (forward, left, right):
        cell = (hx + dx, hy + dy)
        danger.append(int(not board.in_bounds(cell) or cell in blocked))
    near_dynamic = 0

    along = across = kind = 0
    target = fruits.nearest_positive(snake.head)
    if target is not None:
        vx, vy = target.cell[0] - hx, target.cell[1] - hy
        along = int(np.sign(vx * forward[0] + vy * forward[1]))
        across = int(np.sign(vx * right[0] + vy * right[1]))
        kind = POSITIVE.index(target.kind)

    return np.array([*danger, near_dynamic, along + 1, across + 1, kind], dtype=np.int64)
