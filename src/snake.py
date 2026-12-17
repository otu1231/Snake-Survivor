from collections import deque

from .config import MIN_LENGTH

# Kierunki zgodnie z ruchem wskazówek zegara: góra, prawo, dół, lewo.
DIRECTIONS = [(0, -1), (1, 0), (0, 1), (-1, 0)]
STRAIGHT, LEFT, RIGHT = 0, 1, 2


class Snake:
    def __init__(self, head, direction, length):
        self.direction = direction
        dx, dy = DIRECTIONS[direction]
        self.body = deque((head[0] - i * dx, head[1] - i * dy) for i in range(length))
        self.pending_growth = 0

    @property
    def head(self):
        return self.body[0]

    def turn(self, action):
        if action == LEFT:
            self.direction = (self.direction - 1) % 4
        elif action == RIGHT:
            self.direction = (self.direction + 1) % 4

    def move(self):
        dx, dy = DIRECTIONS[self.direction]
        self.body.appendleft((self.head[0] + dx, self.head[1] + dy))
        if self.pending_growth > 0:
            self.pending_growth -= 1
        else:
            self.body.pop()

    def resize(self, delta):
        if delta >= 0:
            self.pending_growth += delta
        elif self.pending_growth > 0:
            self.pending_growth -= 1
        elif len(self.body) > MIN_LENGTH:
            self.body.pop()

    def hits_itself(self):
        return self.head in list(self.body)[1:]

    def blocking_cells(self):
        body = list(self.body)
        return set(body if self.pending_growth else body[:-1])
