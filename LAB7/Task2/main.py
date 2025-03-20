import pygame
import os
pygame.init()

folder_path = "music"
music_files = [f for f in os.listdir(folder_path) if f.endswith(".mp3")]
current = 0
def loadtrack(pos):
    if pos >= len(music_files) or pos < 0:
        return False
    pygame.mixer.music.load(os.path.join(folder_path, music_files[pos]))
    print(f"loaded {music_files[pos]}")
    return True
loadtrack(current)
size = width , height = 500,130
screen = pygame.display.set_mode(size)
play = pygame.image.load("images/play.png")
playRect = play.get_rect()
stop = pygame.image.load("images/stop.png")
stopRect = stop.get_rect()
previous = pygame.image.load("images/previous.png")
previousRect = play.get_rect()
next = pygame.image.load("images/next.png")
nextRect = play.get_rect()
progress_bar = pygame.Rect(50, 350, 400, 10)
running = True
playRect.move_ip(0 , height/2)
stopRect.move_ip(50 , height/2)
previousRect.move_ip(100, height/2)
nextRect.move_ip(150,height/2)
is_paused = False
track_length = 1
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            continue
        if event.type == pygame.MOUSEBUTTONDOWN:
            if playRect.collidepoint(event.pos):
                if is_paused:
                    pygame.mixer.music.unpause()
                    is_paused = False
                else:   
                    pygame.mixer.music.play()
            if stopRect.collidepoint(event.pos):
                if pygame.mixer.music.get_busy():
                    pygame.mixer.music.pause()
                    is_paused = True
            if nextRect.collidepoint(event.pos):
                if loadtrack(current+1):
                    pygame.mixer.music.play()
                    current += 1
                else:
                    pygame.mixer.music.stop()
            if previousRect.collidepoint(event.pos):
                if loadtrack(current-1):
                    pygame.mixer.music.play()
                    current -=1
                else:
                    pygame.mixer.music.stop()
                    pygame.mixer.music.play()
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                if is_paused:
                    pygame.mixer.music.unpause()
                    is_paused = False
                    print("unpaused music!")
                else: 
                    if pygame.mixer.music.get_busy():
                        pygame.mixer.music.pause()
                        is_paused = True
                        print("paused music!")
            if event.key == pygame.K_RIGHT:
                if loadtrack(current+1):
                    pygame.mixer.music.play()
                    current += 1
                else:
                    pygame.mixer.music.stop()
            if event.key == pygame.K_LEFT:
                if loadtrack(current-1):
                    pygame.mixer.music.play()
                    current -=1
                else:
                    pygame.mixer.music.stop()
                    pygame.mixer.music.play()
    screen.fill("grey")
    screen.blit(play,playRect)
    screen.blit(stop,stopRect)
    screen.blit(previous,previousRect)
    screen.blit(next, nextRect)
    pygame.display.flip()