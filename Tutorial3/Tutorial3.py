import pygame
from sys import exit
import random

pygame.init()

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
CONDITION = True
screen=pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Tutorial 3")

surface=pygame.Surface((100,100))

surface.fill((random.randrange(0, 255), random.randrange(0, 255), random.randrange(0, 255)))

dvdlogo = pygame.image.load("Y:\Documents\Git\ToolDevelopment\images\dvd.png").convert()
#dvdlogo = pygame.transform.scale(dvdlogo, (100, 100))

up = False
right = False

x = 0
y = 0

xSpeed = random.randrange(1, 100)
ySpeed = xSpeed

def hitSide():
    surface.fill((random.randrange(0, 255), random.randrange(0, 255), random.randrange(0, 255)))
    xSpeed = random.randrange(1, 100)
    ySpeed = xSpeed
    screen.fill((0, 0, 0))

while CONDITION:
    for event in pygame.event.get():
       if event.type == pygame.QUIT:
           pygame.quit()
           exit()

    if (x > SCREEN_WIDTH):
        right = True
        hitSide()
    elif (x < 0):
        right = False
        hitSide()
    
    if (y > SCREEN_HEIGHT):
        up = True
        hitSide()
    elif (y < 0):
        up = False
        hitSide()
    
    if (right):
        x -= xSpeed
    else:
        x += xSpeed

    if (up):
        y -= ySpeed
    else:
        y += ySpeed

    screen.blit(dvdlogo, (x, y))
    #screen.blit(surface,(x,y))

    pygame.display.update()