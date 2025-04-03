
import pygame
from pygame.locals import *
import sys
from random import choice
import time



pygame.init()


# Variables

HEIGHT = 600
WIDTH = 600
SPEED = 2
FPS = 5
START_COL = 300
START_ROW = 300
SCORE = 0
LEVEL = 1
GAMEOVER = False

# For fps and speed

FramePerSec = pygame.time.Clock()


# Fonts
 
font = pygame.font.SysFont("Verdana", 60)
font_small = pygame.font.SysFont("Verdana", 30)
game_over = font.render("Game Over", True, 'black')

# Set the surface

DISPLAYSURF = pygame.display.set_mode((HEIGHT,WIDTH))
DISPLAYSURF.fill("white")
running = True

# Classes of all objects

class Snake:
    def __init__(self, surface):
        
        self.display_surface = surface
        
        # Start count of blocks of snake is 3

        self.body = [pygame.Vector2(START_COL - col*50 , START_ROW)  for col in range(3)]
        self.direction = pygame.Vector2(50,0)

        # This variable for eaten apple 

        self.has_eaten = False
    def update(self):

        # If snake has eaten apple then we copy all body
        # Otherwise we copy without last block

        if not self.has_eaten:
            body_copy = self.body[:-1]
            body_copy.insert(0 , body_copy[0] + self.direction)
            self.body = body_copy[:]
        else:
            body_copy = self.body[:]
            body_copy.insert(0 , body_copy[0] + self.direction)
            self.body = body_copy[:]
            self.has_eaten = False

        # Checking for coollision of snake with itself , and the borders of game

        if self.body[0].x > WIDTH or self.body[0].x < 0 or self.body[0].y > HEIGHT or self.body[0].y < 0 or any(self.body[0].distance_to(p) <= 1 for p in self.body[1:]):
                global GAMEOVER
                GAMEOVER = True
    def move(self):

        # Cheking presssed keys

        keys = pygame.key.get_pressed()
        if keys[K_RIGHT]:
            self.direction = pygame.Vector2(50,0) if self.direction.x != -50 else self.direction
        if keys[K_LEFT]:
            self.direction = pygame.Vector2(-50,0)if self.direction.x != 50 else self.direction
        if keys[K_UP]:
            self.direction = pygame.Vector2(0,-50)if self.direction.y != 50 else self.direction
        if keys[K_DOWN]:
            self.direction = pygame.Vector2(0,50)if self.direction.y != -50 else self.direction
class Apple:
    def __init__(self,snake,surface):
        self.pos = pygame.Vector2(250,400)
        self.display_surface = surface
        self.snake = snake
        self.set_pos()
    def set_pos(self):

        # Receiving all possible points where apple can appear , and choice some

        available_pos = [pygame.Vector2(x*50,y*50) for x in range(12) for y in range(12) if pygame.Vector2(x,y) not in self.snake.body]
        self.pos = choice(available_pos)
        self.rect = pygame.Rect(self.pos.x , self.pos.y , 50 , 50)
    def draw(self):
        pygame.draw.rect(self.display_surface,  'blue' , self.rect)

# Initialization of objects
snake = Snake(DISPLAYSURF)
apple = Apple(snake ,DISPLAYSURF)


# Main loop

while running:
    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
            sys.exit()
    apple.draw()
    snake.move()

    # Cheking for eaten apple -> increasing score
    # and if score % 4 == 0 then increasing level

    if snake.body[0] == apple.pos:
        snake.has_eaten = True
        SCORE +=1
        if(SCORE % 4 == 0):
            LEVEL += 1
        # FPS is used for speed

        FPS = LEVEL * 4

        # Changing the position of apple

        apple.set_pos()
        apple.draw()
    snake.update()

    # If gameover is true

    if GAMEOVER:

        # Filling screen red , appearing text "GAMEOVER" in the middle
        # Reset all values , and snake

        DISPLAYSURF.fill("Red")
        gameoverstr = font.render("GAME OVER"  , True, "Black")
        scorestr = font_small.render("Your score: " + str(SCORE),True, 'black')
        levelstr = font_small.render("Your level: " + str(LEVEL),True, 'black')
        DISPLAYSURF.blit(gameoverstr , (150 ,150))
        DISPLAYSURF.blit(scorestr , (150,220))
        DISPLAYSURF.blit(levelstr , (150 , 250))
        GAMEOVER = False
        snake = Snake(DISPLAYSURF)
        pygame.display.update()
        FPS = 5
        SCORE = 0
        LEVEL = 1
        apple.set_pos()
        FramePerSec.tick(FPS)
        time.sleep(2)
    else:

        # Drawing all snake's body

        for pos in snake.body:
            pygame.draw.rect(DISPLAYSURF, (255, 0, 0), (pos.x, pos.y, 50, 50))

        # Set and blit all fonts    
        levelstr = font_small.render("LEVEL: " + str(LEVEL), True ,'black')
        scorestr = font_small.render("SCORE: " + str(SCORE), True ,'black')
        DISPLAYSURF.blit(levelstr , (440 , 10))
        DISPLAYSURF.blit(scorestr , (430,50))
        pygame.display.update()
        DISPLAYSURF.fill("white")
        FramePerSec.tick(FPS)