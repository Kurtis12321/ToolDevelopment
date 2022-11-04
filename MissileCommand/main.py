import pygame

import player as PlayerClass
import base as BaseClass
import missile as MissileClass

pygame.init()

# Constants
SCREEN_WIDTH = 800
SCREEN_HIEGHT = 450
NUM_BASES = 3

m_clock = pygame.time.Clock()
m_screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HIEGHT))
m_screen.fill((255, 255, 255))

pygame.display.set_caption('Missile Command')

# Create player and bases
m_Player = PlayerClass.Player(50, 50, 'player')
m_Bases = [NUM_BASES]

# Create missiles
m_EnemyMissile = MissileClass.Missile(25, 50, 'enemyMissile')

for i in range(NUM_BASES):
    m_Bases[i] = BaseClass.Base(10 + i * 5, 200, 'base')

m_running = True
while m_running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            m_running = False

    m_Player.update()
    m_Player.draw(m_screen)

    for i in range(NUM_BASES):
        m_Bases[i].update()
        m_Bases[i].draw(m_screen)

    pygame.display.update()
    m_clock.tick(60)