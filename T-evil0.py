import os
import sys
import platform
import pygame
import random
from tevil0Enemys import Zombie
from pygame import mixer
pygame.init()
try:
    pygame.mixer.init()
except pygame.error:
    os.environ['SDL_AUDIODRIVER'] = 'dummy'
    pygame.mixer.init()
def resource_path(relative_path):

    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")

    return os.path.join(base_path, relative_path)
screen = pygame.display.set_mode((500, 500)) #screen size
pygame.display.set_caption("T-evil 0") #game name
clock = pygame.time.Clock()
font = pygame.font.Font(None, 36)
x, y = 250, 250 #player cords

pygame.mixer.music.load(resource_path("theme.wav"))
pygame.mixer.music.set_volume(0.4)
pygame.mixer.music.play(-1)

def resetgame():
    global x, y, xb, yb, raduis, facing, bulletmove, zombie, score
    x, y = 250, 250 #player cords
    zombie = Zombie()
    xb = x #places the bullet at the player
    yb = y
    raduis = 1
    facing = "north"
    bulletmove = False
    score = 0
running = True
resetgame()
player = pygame.Rect(0, 0, raduis * 10, raduis * 10) #the hitbox
bullet = pygame.Rect(0, 0, raduis * 5, raduis * 5) #bullet hitbox
while running:
    for event in pygame.event.get():#makes the game not crash when closing
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN: #shooting uses a diffrent event bc the other one is continus and breaks
            if event.key == pygame.K_SPACE:
                
                if not bulletmove:
                    xb = x
                    yb = y
                    bulletface = facing
                    bulletmove = True
    clock.tick(30) #fps locked at 30, i dont wanna do 60
    screen.fill((20, 40, 25)) #green ish
    pygame.draw.circle(screen, (100, 50, 50), (x, y), 20)
    
    zombie.gotoplayer(x, y)
    zombie.drawme(screen)
    
    #text
    titleincorner = font.render("T-evil 0", True, (255, 255, 255))
    screen.blit(titleincorner, (10, 10))
    
    titleincornere = font.render(f"Score: {score}", True, (255, 255, 255))
    screen.blit(titleincornere, (10, 250))
    
    titleincornerb = font.render("Version 0.1", True, (255, 255, 255))
    screen.blit(titleincornerb, (10, 450))
    
    titleincornerc = font.render("DevenWebsite", True, (255, 255, 255))
    screen.blit(titleincornerc, (320, 10))
    
    player.center = (x, y) #puts the hitbox where the player is
    bullet.center = (xb, yb) #puts bullet hitbox where player is
    
    keys = pygame.key.get_pressed() #controlls
    if keys[pygame.K_f]: #closes the game
        running = False
    if keys[pygame.K_LEFT]:
        x -= 5
        facing = "west"
    if keys[pygame.K_RIGHT]:
        x += 5
        facing = "east"
    if keys[pygame.K_UP]:
        y -= 5
        facing = "north"
    if keys[pygame.K_DOWN]:
        facing = "south"
        y += 5
    if keys[pygame.K_m]:
        pygame.mixer.music.pause()
    if bulletmove:#bullet controlls
        pygame.draw.circle(screen, (200, 200, 0), (xb, yb), 10)
        
        if bulletface == "north":
            yb -= 15
            if yb < 0:
                bulletmove = False
        if bulletface == "south":
            yb += 15
            if yb > 500:
                bulletmove = False
        if bulletface == "west":
            xb -= 15
            if xb < 0:
                bulletmove = False
        if bulletface == "east":
            xb += 15
            if xb > 500:
                bulletmove = False
    if bulletmove and bullet.colliderect(zombie.rect):
        bulletmove = False
        zombie = Zombie()
        score += 1
    if player and player.colliderect(zombie.rect):
        resetgame()
       
    pygame.display.flip() #refreshs the screen every frame, i think
#DevenWebsite
pygame.quit()
