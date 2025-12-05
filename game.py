import pygame
from settings import *
from core.grid import Grid
from core.astar import a_star
from entities.enemy import Enemy
from entities.tower import Tower
from entities.projectile import Projectile
from entities.wave_manager import WaveManager
from ui.hud import HUD

class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("Tower Defense A*")

        self.clock = pygame.time.Clock()
        self.running = True

        # Core systems
        self.grid = Grid()
        self.path = a_star(self.grid.grid, START, GOAL)
        self.wave_manager = WaveManager()
        self.hud = HUD()

        # Entities
        self.enemies = []
        self.towers = []
        self.projectiles = []

        # Game state
        self.in_menu = True

    # -----------------------------
    # MAIN LOOP
    # -----------------------------
    def run(self):
        while self.running:
            self.clock.tick(FPS)
            self.handle_events()
            if not self.in_menu:
                self.update()
            self.draw()

        pygame.quit()

    # -----------------------------
    # EVENT HANDLER
    # -----------------------------
    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

            # START menu click
            if self.in_menu and event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    self.start_game()

            if not self.in_menu and event.type == pygame.MOUSEBUTTONDOWN:
                mx, my = pygame.mouse.get_pos()
                r = my // CELL_SIZE
                c = mx // CELL_SIZE

                # LEFT CLICK → PLACE TOWER
                if event.button == 1:
                    self.place_tower(r, c)

                # RIGHT CLICK → UPGRADE TOWER
                if event.button == 3:
                    self.upgrade_tower(r, c)

    # -----------------------------
    # START GAME
    # -----------------------------
    def start_game(self):
        self.in_menu = False
        self.wave_manager.start_wave(self.path)

    # -----------------------------
    # PLACE TOWER
    # -----------------------------
    def place_tower(self, r, c):
        # verify money
        if self.hud.money < 50:
            return  

        # cannot place on enemy path or start or goal
        if (r, c) == START or (r, c) == GOAL:
            return

        # temporarily block
        self.grid.block(r, c)
        new_path = a_star(self.grid.grid, START, GOAL)

        # if path invalid → undo
        if new_path is None:
            self.grid.unblock(r, c)
            return

        # valid place
        self.path = new_path
        for e in self.enemies:
            e.path = new_path
            e.index = 0

        tower = Tower(r, c)
        self.towers.append(tower)
        self.hud.money -= 50

    # -----------------------------
    # UPGRADE TOWER
    # -----------------------------
    def upgrade_tower(self, r, c):
        for t in self.towers:
            if t.r == r and t.c == c:
                cost = 30
                if self.hud.money >= cost:
                    t.damage += 10
                    t.range += 1
                    self.hud.money -= cost
                return

    # -----------------------------
    # UPDATE GAME SYSTEM
    # -----------------------------
    def update(self):
        # spawn enemies
        for result in self.wave_manager.update():
            if result == "GOAL":
                self.hud.health -= 1

        # add new spawned enemies
        self.enemies = [e for e in self.wave_manager.enemies if e.alive]

        # update enemies
        for e in self.enemies:
            res = e.update()
            if res == "GOAL":
                self.hud.health -= 1

        # update towers
        for t in self.towers:
            t.update(self.enemies, self.projectiles)

        # update projectiles
        for p in self.projectiles:
            p.update()
        self.projectiles = [p for p in self.projectiles if p.alive]

        # reward gold
        for e in self.enemies:
            if not e.alive:
                self.hud.money += e.reward

        # lose condition
        if self.hud.health <= 0:
            self.running = False

    # -----------------------------
    # DRAW GRID
    # -----------------------------
    def draw_grid(self):
        for r in range(GRID_ROWS):
            for c in range(GRID_COLS):
                color = (60, 60, 60) if self.grid.grid[r][c] == 0 else (20, 20, 20)
                pygame.draw.rect(self.screen, color,
                                 (c*CELL_SIZE, r*CELL_SIZE, CELL_SIZE, CELL_SIZE))
                pygame.draw.rect(self.screen, (100, 100, 100),
                                 (c*CELL_SIZE, r*CELL_SIZE, CELL_SIZE, CELL_SIZE), 1)

    # -----------------------------
    # DRAW EVERYTHING
    # -----------------------------
    def draw(self):
        self.screen.fill((25, 25, 25))

        if self.in_menu:
            self.draw_menu()
            pygame.display.flip()
            return

        self.draw_grid()

        # towers
        for t in self.towers:
            t.draw(self.screen)

        # enemies
        for e in self.enemies:
            e.draw(self.screen)

        # projectiles
        for p in self.projectiles:
            p.draw(self.screen)

        # HUD
        self.hud.draw(self.screen)

        pygame.display.flip()

    # -----------------------------
    # MENU DRAW
    # -----------------------------
    def draw_menu(self):
        font = pygame.font.SysFont("Arial", 50)
        text = font.render("PRESS SPACE TO START", True, (255,255,255))
        self.screen.blit(text, (WIDTH//2 - 300, HEIGHT//2 - 20))
