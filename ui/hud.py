import pygame

class HUD:
    def __init__(self):
        self.health = 20
        self.money = 100
        self.font = pygame.font.SysFont("Arial", 24)

    def draw(self, screen):
        h_text = self.font.render(f"HP: {self.health}", True, (255, 80, 80))
        m_text = self.font.render(f"Gold: {self.money}", True, (255, 255, 100))
        screen.blit(h_text, (10, 10))
        screen.blit(m_text, (10, 40))
