class Board:
    def __init__(self, size):
        self.size = size

    def in_bounds(self, cell):
        x, y = cell
        return 0 <= x < self.size and 0 <= y < self.size
