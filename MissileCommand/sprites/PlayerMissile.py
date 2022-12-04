import pygame
from Utils import LoadImage

G_targetLocation = pygame.math.Vector2(0, 0)
G_xCoord = 0
G_yCoord = 0


class PlayerMissile(pygame.sprite.Sprite):

    #variable to hold the target location of the missile
    targetLocation = pygame.math.Vector2(0, 0)

    def __init__(self, x, y, targetPoint, imgPath):
        super().__init__()

        self.image = LoadImage(imgPath)

        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        G_targetLocation.x = targetPoint[0]
        G_targetLocation.y = targetPoint[1]

    def draw(self, screen):
        self.rect.x = G_xCoord
        self.rect.y = G_yCoord
        screen.blit(self.image, (self.rect.x, self.rect.y))

    def update(self):
        print("Y Target Location: " + str(G_targetLocation.x))
        print("Y Missile Location: " + str(self.rect.y))
        print("X Target Location: " + str(G_targetLocation.y))
        print("X Missile Location: " + str(self.rect.x))
        if (self.rect.y < G_targetLocation.y):
            G_yCoord = int(self.rect.y + 1)
        
        if (self.rect.x < G_targetLocation.x):
            self.rect.x += 1
        elif (self.rect.x > G_targetLocation.x):
            self.rect.x -= 1
