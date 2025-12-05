import pygame

class Button:
    def __init__(self, x, y, w, h, text):
        self.rect = pygame.Rect(x, y, w, h)
        self.text = text
        self.font = pygame.font.SysFont("Arial", 24)

    def draw(self, screen):
        pygame.draw.rect(screen, (100,100,100), self.rect)
        pygame.draw.rect(screen, (200,200,200), self.rect, 2)
        text = self.font.render(self.text, True, (255,255,255))
        screen.blit(text, (self.rect.x+10, self.rect.y+10))

    def clicked(self, pos):
        return self.rect.collidepoint(pos)
