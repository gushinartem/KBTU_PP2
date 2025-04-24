
import pygame
from pygame.locals import *
import sys
from random import choice
from random import randint
import time
from actions import *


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

# For fps and speed and other variables

FramePerSec = pygame.time.Clock()
isFirst = True
done = False
input_box = pygame.Rect(120, 300, 200, 30)
active = False
colorInactive = pygame.Color('lightskyblue3')
colorActive = pygame.Color('dodgerblue2')
color = colorInactive
text = ''
playerName = ''
isPause = False
isContinued = False

# Fonts
fontForName =  pygame.font.SysFont("Verdana", 30)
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
    def to_dict(self):
        return {
            'body': [{'x': v.x, 'y': v.y} for v in self.body],
            'direction': {'x': self.direction.x, 'y': self.direction.y},
            'has_eaten': self.has_eaten
        }
    def from_dict(self , data):
        self.body = [pygame.Vector2(v['x'], v['y']) for v in data['body']]
        d = data['direction']
        self.direction = pygame.Vector2(d['x'], d['y'])
        self.has_eaten = data['has_eaten']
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
        if event.type == KEYDOWN:
            if event.key == K_p:
                DISPLAYSURF.fill((255, 255, 255))
                txtPause = font_small.render("PAUSE" , True, pygame.Color("black"))
                DISPLAYSURF.blit(txtPause , (WIDTH/2 - 50 , HEIGHT/2 - 50))
                pygame.display.update()
                isPause = True
            if event.key == K_u:
                DISPLAYSURF.fill((255, 255, 255))
                txtPause = font_small.render("UnPAUSE" , True, pygame.Color("black"))
                DISPLAYSURF.blit(txtPause , (WIDTH/2 - 50 , HEIGHT/2 - 50))
                pygame.display.update()
                isPause = False
                time.sleep(1)
            if event.key == K_s and isPause:
                DISPLAYSURF.fill((255, 255, 255))
                txtPause = font_small.render("Saving your data to db" , True, pygame.Color("black"))
                DISPLAYSURF.blit(txtPause , (WIDTH/2 - 150 , HEIGHT/2 - 50))
                saveData(playerName, SCORE , LEVEL , snake.to_dict())
                pygame.display.update()
                time.sleep(1)
                pygame.quit()
                sys.exit()
    if isPause:
        continue
    if isFirst:
        while not done:
            for event in pygame.event.get():
                if event.type == QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if input_box.collidepoint(event.pos):
                        active = True
                    else:
                        active = False
                    color = colorActive if active else colorInactive
                if event.type == pygame.KEYDOWN:
                    if active:
                        if event.key == pygame.K_RETURN:
                            playerName = text
                            done = True
                            text = ''
                        elif event.key == pygame.K_BACKSPACE:
                            text = text[:-1]
                        else:
                            text += event.unicode
            DISPLAYSURF.fill((255, 255, 255))
            txtSurface = fontForName.render(text, True, pygame.Color("black"))
            width = max(400 , txtSurface.get_width()+10)
            input_box.w = width
            DISPLAYSURF.blit(txtSurface, (input_box.x, input_box.y-5))
            pygame.draw.rect(DISPLAYSURF, color, input_box, 1)

            infoText = fontForName.render("Enter your name", True, pygame.Color("black"))
            DISPLAYSURF.blit(infoText, (input_box.x, input_box.y-60))
            pygame.display.flip()
            FramePerSec.tick(30)
        if checkIfExistsInSankes(playerName):
            playerData  = getData(playerName)
            snake.from_dict(playerData[0][2])
            LEVEL = playerData[0][4]
            SCORE = playerData[0][3]
            FPS = LEVEL * 4
            isContinued = True
        isFirst = False
    apple.draw()
    snake.move()
    # Cheking for eaten apple -> increasing score
    # and if score % 4 == 0 then increasing level

    if snake.body[0] == apple.pos:
        scores = [0.5,0.75,1]
        old_score = SCORE
        SCORE += scores[randint(0,2)]
        if SCORE % 4 < 1 and SCORE > 1:
            LEVEL += 1
        if abs(int(old_score) - int(SCORE)) == 1:
            snake.has_eaten = True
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
        time.sleep(2)
        addToLeader(playerName , SCORE , LEVEL)
        DISPLAYSURF.fill("white")
        top = topScore()
        topText = font.render("TOP" , True , 'black')
        DISPLAYSURF.blit(topText , (WIDTH/2 - 50 , 1))
        i  = 1
        for row in top:
            name = font_small.render(str(i) + " : " +row[1] , True , 'black')
            score = font_small.render("Score : " +str(row[2]) , True , 'black')
            level = font_small.render("Level : " +str(row[3]) , True , 'black')
            DISPLAYSURF.blit(name , (30, 55*i))
            DISPLAYSURF.blit(score , (200, 55*i ))
            DISPLAYSURF.blit(level , (400, 55*i))
            i+=1
        pygame.display.update()
        time.sleep(4)
        apple.set_pos()
        FramePerSec.tick(FPS)
        FPS = 5
        SCORE = 0
        LEVEL = 1
        if isContinued:
            delData(playerName)
            isContinued = False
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