import pygame

pygame.init()
size = width , height = 1200 , 800
screen = pygame.display.set_mode(size)
circle_pos = pygame.Vector2(screen.get_width()/2 , screen.get_height()/2)

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            continue
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                print("k_up")
                if circle_pos.y > 25:
                    circle_pos.y -= 20
            if event.key == pygame.K_DOWN:
                if circle_pos.y < height-25:
                    circle_pos.y += 20
            if event.key == pygame.K_RIGHT:
                print("k_right")
                if circle_pos.x < width-25:
                    circle_pos.x += 20
            if event.key == pygame.K_LEFT:
                print("k_left")
                if circle_pos.x > 25:
                    circle_pos.x -= 20
    screen.fill("white")

    pygame.draw.circle(screen, "red" , circle_pos , 25)

    pygame.display.flip()