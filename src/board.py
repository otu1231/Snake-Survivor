def manhattan(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


class Board:
    def __init__(self, size):
        self.size = size

    def in_bounds(self, cell):
        x, y = cell
        return 0 <= x < self.size and 0 <= y < self.size

    def free_cells(self, occupied):
        return [(x, y) for x in range(self.size) for y in range(self.size) if (x, y) not in occupied]
