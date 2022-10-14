import pygame
from sys import exit

pygame.init

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
CONDITION = True
screen=pygame.display.set_mode(SCREEN_WIDTH, SCREEN_HEIGHT)

while CONDITION:
    for event in pygame.event.get():
       if event.type == pygame.QUIT:
           pygame.quit()
           exit()
