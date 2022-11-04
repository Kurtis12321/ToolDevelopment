import pygame

class Missile(pygame.sprite.Sprite):
    def __init__(self, x, y, imgPath):
        super().__init__()

        self.image = pygame.image.load('assets/images/' + imgPath + '.png')

        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

    def draw(self, screen):
        screen.blit(self.image, (self.rect.x, self.rect.y))

    def update(self):
        self.rect.y += 1