import pygame
import os

G_WORKING_DIR = os.path.dirname(os.path.abspath(__file__))

def LoadImage(imgPath):
    print(os.path.join(G_WORKING_DIR, 'assets\\images\\', imgPath + '.png'))
    return pygame.image.load(os.path.join(G_WORKING_DIR, 'assets\\images\\', imgPath + '.png'))