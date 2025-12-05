from settings import GRID_ROWS, GRID_COLS

class Grid:
    def __init__(self):
        self.grid = [[0 for _ in range(GRID_COLS)] for _ in range(GRID_ROWS)]

    def block(self, r, c):
        self.grid[r][c] = 1

    def unblock(self, r, c):
        self.grid[r][c] = 0

    def is_blocked(self, r, c):
        return self.grid[r][c] == 1
