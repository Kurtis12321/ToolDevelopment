import pygame
import random
from sys import exit
from pygame import mixer

pygame.init()

SCREEN_WIDTH= 800
SCREEN_HIGHT=450
screen= pygame.display.set_mode((SCREEN_WIDTH,SCREEN_HIGHT))
pygame.display.set_caption('Tutorial4')
screen.fill((255, 255, 255))
clock = pygame.time.Clock()

sky_surface= pygame.image.load('Y:/Documents/Git/ToolDevelopment/assets/images/sky.png').convert()
ground_surface= pygame.image.load('Y:/Documents/Git/ToolDevelopment/assets/images/ground.png').convert()

test_font= pygame.font.Font(None, 50) 
Text_surface= test_font.render('my game',False,'Green')

class food(pygame.sprite.Sprite):
   def __init__(self,WIDTH,HIGHT,COLOR):            # constructor
      super().__init__()

      self.image = pygame.Surface([WIDTH, HIGHT])
      self.image.fill(COLOR)
      self.rect = self.image.get_rect()


class greenSnake(pygame.sprite.Sprite):
    def __init__(self,x,y): 
        super().__init__()

        self.image = pygame.image.load('Y:/Documents/Git/ToolDevelopment/assets/images/Green_Snake_Pixel.png')

        self.image.set_colorkey((255,255,255))

        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
    
class cobraSnake(pygame.sprite.Sprite):
        
    def __init__(self,x,y): 
        super().__init__()

        self.image = pygame.image.load('Y:/Documents/Git/ToolDevelopment/assets/images/Cobra_Pixel.png')
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        
        

        
def show_score(x,y):
    score= pygame.font.Font(None, 50)
    score = score.render('Score:' + str(score_value),True,(0,0,0))
    screen.blit(score,(x,y))
        
        
X=random.randint(40,200)
Y=random.randint(0,100)
score_value= 50

my_snake1= cobraSnake(50,100)
my_snake2= cobraSnake(200,300)
my_snake3=greenSnake(0,0)

my_food=food(50,50,(255,255,0))

Two_snakes_group= pygame.sprite.Group()
Two_snakes_group.add(my_snake1,my_snake2)

one_snake_group=pygame.sprite.Group()
one_snake_group.add(my_snake3)

food_group=pygame.sprite.Group()
food_group.add(my_food)




#******************Sound Effects********************************

#mixer.music.load('snake/background.wav')
#mixer.music.play(1)



#******************Main Game Loop********************************
VEL=1 # this means the speed of the press
CONDITION= True
while CONDITION:
    screen.fill((0,0,0))
    for event in pygame.event.get():
      if event.type== pygame.QUIT:
        pygame.quit()
        exit() 
    
    screen.blit(sky_surface,(0,0))
    screen.blit(ground_surface,(0,300))
    one_snake_group.draw(screen)
    
    Two_snakes_group.draw(screen)


    #---------Event condition------

    userInput=pygame.key.get_pressed()
    if userInput [pygame.K_LEFT]:
        print(' key is pressed to the left')
        my_snake1.rect.x=my_snake1.rect.x-VEL
        keysound = mixer.Sound("Y:/Documents/Git/ToolDevelopment/assets/sounds/laser.wav")
        keysound.play()
    if userInput [pygame.K_RIGHT]:
        print(' key is pressed to the right')
        my_snake1.rect.x=my_snake1.rect.x+VEL
    if userInput [pygame.K_DOWN]:
        print(' key is pressed to the down')
        my_snake1.rect.y=my_snake1.rect.y+VEL
     
    if userInput [pygame.K_UP]:
        print(' Green Snake key is pressed to the up')
        my_snake1.rect.y=my_snake1.rect.y-VEL
    
    show_score(X,Y)
  
    pygame.display.update()
    clock.tick(120)
    #pygame.time.delay(100)



