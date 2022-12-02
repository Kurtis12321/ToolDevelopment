import pygame
import os
import json

G_WORKING_DIR = os.path.dirname(os.path.abspath(__file__))

def LoadImage(imgPath):
    print(os.path.join(G_WORKING_DIR, 'assets\\images\\', imgPath + '.png'))
    return pygame.image.load(os.path.join(G_WORKING_DIR, 'assets\\images\\', imgPath + '.png'))

# A function to check if a save file exists for a specified player name
def DoesSaveFileExist(playerName):
    return os.path.exists(os.path.join(G_WORKING_DIR, 'saves\\' + playerName + '.json'))

# Will read a json file to retrieve the player's save data
def ReadSaveFile(playerName):
    with open(os.path.join(G_WORKING_DIR, 'saves\\' + playerName + '.json')) as saveFile:
        return json.load(saveFile)

# Writes players save data to a json file
def WriteSaveFile(playerData, playerName):
    with open(os.path.join(G_WORKING_DIR, 'saves\\' + playerName + '.json'), 'w') as saveFile:
        json.dump(playerData, saveFile)