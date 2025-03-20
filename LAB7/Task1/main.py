import pygame
import datetime

pygame.init()

WIDTH, HEIGHT = 600, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Clock")

clock_face = pygame.image.load("mickey/mickey.jpeg")
clock_face = pygame.transform.scale(clock_face, (WIDTH, HEIGHT))

minute_hand = pygame.image.load("mickey/minute.png")
second_hand = pygame.image.load("mickey/second.png")
minute_hand = pygame.transform.scale(minute_hand, (minute_hand.get_width() * 0.85, minute_hand.get_height() * 0.85))
second_hand = pygame.transform.scale(second_hand, (second_hand.get_width() * 0.20, second_hand.get_height() * 0.20)) 

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    now = datetime.datetime.now()
    minutes = now.minute
    seconds = now.second
    second_angle = -seconds * 6
    minute_angle = -minutes * 6
    rotated_second_hand = pygame.transform.rotate(second_hand, second_angle)
    rotated_minute_hand = pygame.transform.rotate(minute_hand, minute_angle)
    second_rect = rotated_second_hand.get_rect(center = (298,305))
    minute_rect = rotated_minute_hand.get_rect(center = (340,285))
    screen.blit(clock_face, (0, 0))
    screen.blit(rotated_minute_hand, minute_rect.topleft)
    screen.blit(rotated_second_hand, second_rect.topleft)
    pygame.display.flip()

pygame.quit()