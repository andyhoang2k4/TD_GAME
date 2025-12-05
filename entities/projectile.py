import pygame
from settings import CELL_SIZE

class Projectile:
    def __init__(self, c, r, target, damage):
        self.x = c
        self.y = r
        self.target = target
        self.damage = damage
        self.speed = 0.25
        self.alive = True

    def update(self):
        if not self.target.alive:
            self.alive = False
            return

        dx = self.target.x - self.x
        dy = self.target.y - self.y

        # di chuyển từng bước nhỏ
        self.x += dx * self.speed
        self.y += dy * self.speed

        # nếu chạm đích
        if abs(dx) < 0.3 and abs(dy) < 0.3:
            self.target.hp -= self.damage
            if self.target.hp <= 0:
                self.target.alive = False
            self.alive = False

    def draw(self, screen):
        pygame.draw.circle(
            screen,
            (255, 255, 0),
            (int(self.x * CELL_SIZE + CELL_SIZE/2),
             int(self.y * CELL_SIZE + CELL_SIZE/2)),
            5
        )
