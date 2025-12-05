import pygame
from settings import CELL_SIZE

class Enemy:
    def __init__(self, path, speed=0.1, hp=50, reward=10):
        self.path = path
        self.index = 0
        self.x, self.y = path[0][1], path[0][0]
        self.speed = speed
        self.hp = hp
        self.reward = reward
        self.alive = True

    def update(self):
        if not self.alive: return

        if self.index < len(self.path):
            r, c = self.path[self.index]
            self.x += (c - self.x) * self.speed
            self.y += (r - self.y) * self.speed

            # chuyển điểm tiếp theo nếu gần
            if abs(self.x - c) < 0.05 and abs(self.y - r) < 0.05:
                self.x = c
                self.y = r
                self.index += 1
        else:
            # tới goal -> mất máu player
            self.alive = False
            return "GOAL"

    def draw(self, screen):
        if not self.alive: return
        pygame.draw.rect(
            screen,
            (200, 50, 50),
            (self.x * CELL_SIZE, self.y * CELL_SIZE, CELL_SIZE, CELL_SIZE)
        )
