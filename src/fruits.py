from dataclasses import dataclass

from .board import manhattan
from .config import BONUS_LIFETIME, BONUS_SPAWN_PROB, GOLDEN_PROB, MAX_POISON, POISON_SPAWN_PROB


@dataclass(frozen=True)
class FruitType:
    name: str
    points: int
    growth: int


NORMAL = FruitType("zwykly", 10, 1)
GOLDEN = FruitType("zloty", 30, 2)
POISON = FruitType("trujacy", -15, -1)
BONUS = FruitType("bonus", 20, 0)
POSITIVE = (NORMAL, GOLDEN, BONUS)


@dataclass
class Fruit:
    kind: FruitType
    cell: tuple
    ttl: int | None = None


class Fruits:
    def __init__(self, rng, special):
        self.rng = rng
        self.special = special
        self.items = []

    @property
    def cells(self):
        return {fruit.cell for fruit in self.items}

    def count(self, kind):
        return sum(fruit.kind is kind for fruit in self.items)

    def nearest_positive(self, cell):
        targets = [fruit for fruit in self.items if fruit.kind in POSITIVE]
        return min(targets, key=lambda fruit: manhattan(fruit.cell, cell), default=None)

    def eat(self, cell):
        for fruit in self.items:
            if fruit.cell == cell:
                self.items.remove(fruit)
                return fruit.kind
        return None

    def update(self, free_cells):
        for fruit in self.items:
            if fruit.ttl is not None:
                fruit.ttl -= 1
        self.items = [fruit for fruit in self.items if fruit.ttl != 0]

        free = [cell for cell in free_cells if cell not in self.cells]
        if self.count(NORMAL) + self.count(GOLDEN) == 0:
            golden = self.special and self.rng.random() < GOLDEN_PROB
            self._spawn(GOLDEN if golden else NORMAL, free)
        if not self.special:
            return
        if self.count(POISON) < MAX_POISON and self.rng.random() < POISON_SPAWN_PROB:
            self._spawn(POISON, free)
        if self.count(BONUS) == 0 and self.rng.random() < BONUS_SPAWN_PROB:
            self._spawn(BONUS, free, BONUS_LIFETIME)

    def _spawn(self, kind, free, ttl=None):
        if free:
            cell = free.pop(self.rng.integers(len(free)))
            self.items.append(Fruit(kind, cell, ttl))
