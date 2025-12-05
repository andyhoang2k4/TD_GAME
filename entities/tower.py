import pygame
from settings import CELL_SIZE

class Tower:
    def __init__(self, r, c):
        self.r = r
        self.c = c
        self.range = 5
        self.damage = 15
        self.cooldown = 30
        self.cooldown_counter = 0

    def in_range(self, enemy):
        dist = abs(enemy.x - self.c) + abs(enemy.y - self.r)
        return dist <= self.range

    def update(self, enemies, projectiles):
        if self.cooldown_counter > 0:
            self.cooldown_counter -= 1
            return

        for e in enemies:
            if self.in_range(e):
                # bắn đạn
                from entities.projectile import Projectile
                projectiles.append(Projectile(self.c, self.r, e, self.damage))
                self.cooldown_counter = self.cooldown
                break

    def draw(self, screen):
        pygame.draw.rect(
            screen,
            (50, 200, 50),
            (self.c * CELL_SIZE, self.r * CELL_SIZE, CELL_SIZE, CELL_SIZE)
        )
