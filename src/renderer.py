import pygame

from .config import CELL_SIZE, FPS, INFO_HEIGHT

BACKGROUND = (20, 20, 20)
GRID = (40, 40, 40)
HEAD = (80, 220, 100)
BODY = (40, 160, 70)
TEXT = (230, 230, 230)
FRUIT_COLORS = {
    "zwykly": (220, 50, 50),
    "zloty": (255, 200, 0),
    "trujacy": (150, 60, 200),
    "bonus": (0, 190, 230),
}


class Renderer:
    def __init__(self, grid_size):
        pygame.init()
        self.grid_size = grid_size
        side = grid_size * CELL_SIZE
        self.screen = pygame.display.set_mode((side, side + INFO_HEIGHT))
        pygame.display.set_caption("Snake Survivor")
        self.font = pygame.font.SysFont("consolas", 18)
        self.clock = pygame.time.Clock()

    def _draw_cell(self, cell, color):
        x, y = cell
        rect = (x * CELL_SIZE, y * CELL_SIZE + INFO_HEIGHT, CELL_SIZE, CELL_SIZE)
        pygame.draw.rect(self.screen, color, rect)

    def draw(self, env):
        pygame.event.pump()
        self.screen.fill(BACKGROUND)
        for x in range(self.grid_size):
            for y in range(self.grid_size):
                rect = (x * CELL_SIZE, y * CELL_SIZE + INFO_HEIGHT, CELL_SIZE, CELL_SIZE)
                pygame.draw.rect(self.screen, GRID, rect, 1)
        for fruit in env.fruits.items:
            x, y = fruit.cell
            center = (x * CELL_SIZE + CELL_SIZE // 2, y * CELL_SIZE + INFO_HEIGHT + CELL_SIZE // 2)
            pygame.draw.circle(self.screen, FRUIT_COLORS[fruit.kind.name], center, CELL_SIZE // 2 - 4)
            if fruit.ttl is not None:
                label = self.font.render(str(fruit.ttl), True, BACKGROUND)
                self.screen.blit(label, label.get_rect(center=center))
        for cell in list(env.snake.body)[1:]:
            self._draw_cell(cell, BODY)
        self._draw_cell(env.snake.head, HEAD)
        info = f"Punkty: {env.score}  Dlugosc: {len(env.snake.body)}  Krok: {env.steps}"
        self.screen.blit(self.font.render(info, True, TEXT), (8, 5))
        pygame.display.flip()
        self.clock.tick(FPS)

    def close(self):
        pygame.quit()
