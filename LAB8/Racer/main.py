import pygame, sys
from pygame.locals import *
import random
import time
pygame.init()
 

# Set FPS 
FPS = 60
FramePerSec = pygame.time.Clock()
 
# Predefined some colors

BLUE  = (0, 0, 255)
RED   = (255, 0, 0)
GREEN = (0, 255, 0)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
 
# Screen information

SCREEN_WIDTH = 400
SCREEN_HEIGHT = 600
SPEED = 5
SCORE = 0

# Set the display ,background, and fonts

DISPLAYSURF = pygame.display.set_mode((400,600))
DISPLAYSURF.fill(WHITE)
background = pygame.image.load("images/Road.jpeg")
background = pygame.transform.scale(background , (400,600))
pygame.display.set_caption("Game")
font = pygame.font.SysFont("Verdana", 60)
font_small = pygame.font.SysFont("Verdana", 30)
game_over = font.render("Game Over", True, BLACK)
 

# Descriptions of classes

class Enemy(pygame.sprite.Sprite):
      def __init__(self):
        super().__init__() 
        self.image = pygame.image.load("images/Enemy.png")
        self.image = pygame.transform.scale_by(self.image , 0.7)
        self.rect = self.image.get_rect()
        self.rect.center=(random.randint(40,SCREEN_WIDTH-40),0) 
 
      def move(self):
        self.rect.move_ip(0,SPEED)
        if (self.rect.bottom > 600):
            self.rect.top = 0

            # Loop for cheking if enemy rect is on top of coin rect
            # If yes then it change the x value and checking again

            while True:
                x = random.randint(30,370)
                self.rect.center = (x,0)
                if pygame.sprite.spritecollideany(self, other) == None:
                    break
 
 
 
class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__() 
        self.image = pygame.image.load("images/Player.png")
        self.rect = self.image.get_rect()
        self.rect.center = (160, 520)
    def move(self):
        pressed_keys = pygame.key.get_pressed()
        if self.rect.left > 0:
              if pressed_keys[K_LEFT]:
                  self.rect.move_ip(-5, 0)
        if self.rect.right < SCREEN_WIDTH:        
              if pressed_keys[K_RIGHT]:
                  self.rect.move_ip(5, 0)



class Coin(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.image.load("images/Steak.png")
        self.image = pygame.transform.scale_by(self.image , 0.08)
        self.rect = self.image.get_rect()
        self.rect.center=(random.randint(40,SCREEN_WIDTH-40),0) 
    def move(self):
        self.rect.move_ip(0,SPEED)
        if(self.rect.bottom > 600):
            self.rect.top = 0

            # Loop for cheking if coin rect is on top of enemy rect
            # If yes then it change the x value and checking again

            while True:
                x = random.randint(30,370)
                self.rect.center = (x,0)
                if pygame.sprite.spritecollideany(self, enemies) == None:
                    break

# Initialization of all objects

P1 = Player()
E1 = Enemy()
C1 = Coin()

# Creating Sprite Groups

enemies = pygame.sprite.Group()
other = pygame.sprite.Group()
all_sprites = pygame.sprite.Group()
enemies.add(E1)
other.add(C1)
all_sprites.add(P1)
all_sprites.add(E1)
all_sprites.add(C1)

# User event 

INC_SPEED = pygame.USEREVENT + 1
pygame.time.set_timer(INC_SPEED,10000)

# LOOP

while True:     
    for event in pygame.event.get():
        if event.type == INC_SPEED:
            SPEED+=2              
        if event.type == QUIT:
            pygame.quit()
            sys.exit()

    # Blit the background and score

    DISPLAYSURF.blit(background, (0,0))
    scores = font_small.render(str(SCORE), True ,WHITE)
    DISPLAYSURF.blit(scores , (370,10))

    # Blit other spirtes

    for entity in all_sprites:
        DISPLAYSURF.blit(entity.image , entity.rect)
        entity.move()

    # Checking if player get some bonus or coin

    if pygame.sprite.spritecollideany(P1 , other):
        if(isinstance(pygame.sprite.spritecollideany(P1 , other) , Coin)):
           c = pygame.sprite.spritecollideany(P1 , other)
           SCORE+=1
           while True:
                x = random.randint(30,370)
                c.rect.center = (x,0)
                if pygame.sprite.spritecollideany(c, enemies) == None:
                    break

    # Cheking if player failed 

    if pygame.sprite.spritecollideany(P1 , enemies):
        time.sleep(0.5)
        DISPLAYSURF.fill(RED)
        DISPLAYSURF.blit(game_over, (30,250))
        pygame.display.update()
        for entity in all_sprites:
            entity.kill()
        time.sleep(2)
        pygame.quit()
        sys.exit()
    pygame.display.update()
    FramePerSec.tick(FPS)