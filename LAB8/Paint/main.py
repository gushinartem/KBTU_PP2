import pygame
from pygame.locals import *
import sys
import tkinter
from tkinter import colorchooser
pygame.init()


HEIGHT = 500
WIDTH = 500
COLOR = "WHITE"
SHAPE = "LINE"
PREVCOLOR = ""
DISPLAYSURF = pygame.display.set_mode((HEIGHT , WIDTH))
last_pos = None
drawing = False

def DrawLine(surface , pos, last_pos , size):
    pygame.draw.line(DISPLAYSURF, COLOR, last_pos, pos, size)
def DrawRectangle(surface, x1 , x2 , y1, y2):
    pygame.draw.rect(DISPLAYSURF, COLOR, pygame.Rect(min(x1, x2), min(y1, y2), abs(x2 - x1), abs(y2 - y1)))
def DrawCircle(surface,x1, x2 , y1, y2 ):
    radius = int(((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5) // 2
    center = ((x1 + x2) // 2, (y1 + y2) // 2)
    pygame.draw.circle(DISPLAYSURF, COLOR, center, radius)
def ChooseColor():
    ColorCode = colorchooser.askcolor(title="Pick a color")[0]
    return ColorCode if ColorCode else (0, 0, 0)


running = True



while running:
    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
            sys.exit()
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_l:
                SHAPE = "LINE"
            elif event.key == pygame.K_r:
                SHAPE = "RECT"
            elif event.key == pygame.K_c:
                SHAPE = "CIRCLE"
            elif event.key == pygame.K_e:
                SHAPE = "ERASER"
            elif event.key == pygame.K_SPACE:
                COLOR = ChooseColor()

        elif event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                drawing = True
                last_pos = event.pos
            if event.button == 3:
                SHAPE = ''
        elif event.type == pygame.MOUSEBUTTONUP:
            if event.button == 1:
                if SHAPE == 'RECT':
                    x1 , y1= last_pos
                    x2 , y2 = event.pos
                    DrawRectangle(DISPLAYSURF , x1 , x2 , y1, y2)
                elif SHAPE == "CIRCLE":
                    x1, y1 = last_pos
                    x2, y2 = event.pos
                    DrawCircle(DISPLAYSURF , x1 ,x2 , y1, y2)
                drawing = False
                last_pos = None
        
        elif event.type == pygame.MOUSEMOTION:
            if drawing:
                if SHAPE == 'LINE':
                    DrawLine(DISPLAYSURF , event.pos , last_pos , 3)
                    last_pos = event.pos
                if SHAPE == "ERASER":
                    PREVCOLOR = COLOR
                    COLOR = 'BLACK'
                    DrawLine(DISPLAYSURF , event.pos , last_pos  ,20)
                    last_pos = event.pos
                    COLOR  = PREVCOLOR  
    pygame.display.update()

            
