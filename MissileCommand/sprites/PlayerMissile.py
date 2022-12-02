import pygame
from Utils import LoadImage

G_targetLocation = pygame.math.Vector2(0, 0)

class PlayerMissile(pygame.sprite.Sprite):

    #variable to hold the target location of the missile
    targetLocation = pygame.math.Vector2(0, 0)

    def __init__(self, x, y, targetPoint, imgPath):
        super().__init__()

        self.image = LoadImage(imgPath)

        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        G_targetLocation = pygame.math.Vector2(targetPoint)

    def draw(self, screen):
        screen.blit(self.image, (self.rect.x, self.rect.y))

    #Create an explosion that destroys the missile and any enemy missiles in the area
    #def explode(self):
    #    self.kill()

    def update(self):
        if (self.rect.y < G_targetLocation.y):
            self.rect.y += 1
        
        if (self.rect.x < G_targetLocation.x):
            self.rect.x += 1
        elif (self.rect.x > G_targetLocation.x):
            self.rect.x -= 1

        #if (self.rect.x == G_targetLocation.x and self.rect.y == G_targetLocation.y):
            #explode()
