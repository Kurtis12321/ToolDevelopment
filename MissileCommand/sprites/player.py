import pygame
from Utils import LoadImage
from Utils import ReadSaveFile
from Utils import WriteSaveFile
from Utils import DoesSaveFileExist

class SaveData:

    m_name = 'player'
    m_highScore = 0
    m_missilesShot = 0
    m_missilesHit = 0

class Player(pygame.sprite.Sprite):

    m_saveData = SaveData()

    m_name = 'player'
    m_highScore = 0
    m_missilesShot = 0
    m_missilesHit = 0
    m_accuracy = 0

    # Constructor (x, y, imgPath = img file name)
    def __init__(self, x, y, imgPath, playerName):
        super().__init__()

        # If a save file exists, read it and set the player's variables
        if DoesSaveFileExist(playerName):
            m_saveData = ReadSaveFile(playerName)
        else: # If a save file does not exist, create a new one
            m_saveData.m_name = input('Enter your name: ')
            WriteSaveFile(m_saveData)

        self.m_highScore = self.m_saveData['score']
        self.m_missilesShot = self.m_saveData['missilesShot']
        self.m_missilesHit = self.m_saveData['missilesHit']
        self.m_accuracy = self.m_missilesHit / self.m_missilesShot

        self.image = LoadImage(imgPath)

        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

    def draw(self, screen):
        screen.blit(self.image, (self.rect.x, self.rect.y))

    def GetMousePos(self):
        return pygame.mouse.get_pos()

    