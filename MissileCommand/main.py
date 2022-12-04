import pygame
import Utils

import sprites.player as PlayerClass
import sprites.base as BaseClass
import sprites.missile as MissileClass
import sprites.crosshair as CrosshairClass
import sprites.PlayerMissile as PlayerMissileClass

pygame.init()

# Constants
G_SCREEN_WIDTH = 800
G_SCREEN_HIEGHT = 450
G_NUM_BASES = 3

m_clock = pygame.time.Clock()
m_screen = pygame.display.set_mode((G_SCREEN_WIDTH, G_SCREEN_HIEGHT))
m_screen.fill((255, 255, 255))

pygame.display.set_caption('Missile Command')

# Get the players name
m_playerName = input('Enter your name: ')

if (Utils.DoesSaveFileExist()):
    m_saveDataFile = Utils.ReadSaveFile()


    

# Create player and bases
m_player = PlayerClass.Player(50, 50, 'player', m_saveDataFile)
m_bases = [G_NUM_BASES]

# Create missiles
m_enemyMissile = MissileClass.Missile(25, 50, 'enemyMissile')

#m_playerMissile = MissileClass.Missile(m_player.rect.x, m_player.rect.y, 'playerMissile')

# Create bases
#for i in range(G_NUM_BASES):
    #m_bases[i] = BaseClass.Base(10 + i * 5, 200, 'base')

# Create crosshair
m_crosshair = CrosshairClass.Crosshair(0, 0, 'crosshair')

# Hide cursor
pygame.mouse.set_visible(False)

# Game loop
m_running = True
while m_running:
    m_hasFired = False
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            m_running = False

        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                m_playerMissile = PlayerMissileClass.PlayerMissile(m_player.rect.x, m_player.rect.y, pygame.mouse.get_pos(), 'playerMissile')
                m_hasFired = True

    m_screen.fill((0, 255, 255))

    m_player.update()
    m_player.draw(m_screen)

    if m_hasFired:
        m_playerMissile.update()
        m_playerMissile.draw(m_screen)

    #for i in range(G_NUM_BASES):
        #m_bases[i].update()
        #m_bases[i].draw(m_screen)

    m_crosshair.draw(m_screen)
    m_crosshair.update()

    pygame.display.update()
    m_clock.tick(60)