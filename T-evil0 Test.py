import os
import sys
import platform
import pygame
import random
import gif_pygame
from tevil0Enemys import Zombie
from tevil0Enemys import ScaredZombie
from tevil0Enemys import Bigboy
from tevil0Enemys import BrokenBubb
from tevil0Enemys import Pixi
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

icon = pygame.image.load(resource_path("icont.png"))
pygame.display.set_icon(icon)

screen = pygame.display.set_mode((500, 500)) #screen size
pygame.display.set_caption("T-evil 0") #game name
clock = pygame.time.Clock()
font = pygame.font.Font(None, 36)
fontbigboy = pygame.font.Font(None, 10)

playlist = [
    resource_path("ultraepictheme.wav"),
    resource_path("theme.wav"),
    resource_path("teleportme.wav"),
]

current_song_index = 0

MUSIC_END = pygame.USEREVENT + 1
pygame.mixer.music.set_endevent(MUSIC_END)

menu = 0

renderzombie = False

notebook = 1

page = resource_path("notebook1.png")

if notebook == 1:
    page = resource_path("notebook1.png")

notebook1 = pygame.image.load(page).convert_alpha()
notebook1 = pygame.transform.scale(notebook1, (500, 500))
notebook1rect = notebook1.get_rect(center=(250, 250))

def play_next_song():
  global current_song_index
  if playlist:
    pygame.mixer.music.load(playlist[current_song_index])
    pygame.mixer.music.set_volume(0.4)
    pygame.mixer.music.play()

    current_song_index = (current_song_index + 1) % len(playlist)

play_next_song()

startupyes = True
startupyess = False
startupgifs = gif_pygame.load(resource_path("Amazing.gif"))
startupgif = gif_pygame.load(resource_path("Amazing.gif"))

for i in range(len(startupgif._frames)):

    frame_surface, duration = startupgif._frames[i]
    
    scaled_frame = pygame.transform.scale(frame_surface, (500, 500))
    
    startupgif._frames[i] = (scaled_frame, duration)
def resetgame():
    global x, y, xb, yb, raduis, facing, bulletmove, zombie, score, scaredzombie, spawnzomb, randozombie, bigboy, chanceszom, brokenbubb, pixi
    x, y = 250, 250 #player cords
    zombie = Zombie(x, y)
    scaredzombie = ScaredZombie(x, y)
    pixi = Pixi(x, y)
    xb = x #places the bullet at the player
    yb = y
    raduis = 1
    facing = "north"
    bulletmove = False
    score = 0
    bigboy = Bigboy(x, y)
    spawnzomb = True
    chanceszom = [1, 1, 1, 1, 2, 2, 3, 4, 4, 5]
    randozombie = random.choice(chanceszom)
    brokenbubb = BrokenBubb(x, y) 
def randomzombie():
    if randozombie == 1:
        zombie.gotoplayer(x, y)
        zombie.drawme(screen)
        spawnzomb = False
    if randozombie == 2:
        scaredzombie.gotoplayer(x, y)
        scaredzombie.drawme(screen)
        spawnzomb = False
    if randozombie == 3:
        bigboy.gotoplayer(x, y)
        bigboy.drawme(screen)
        spawnzomb = False
    if randozombie == 4:
        brokenbubb.gotoplayer(x, y)
        brokenbubb.drawme(screen)
        spawnzomb = False
    if randozombie == 5:
        pixi.gotoplayer(x, y)
        pixi.drawme(screen)
        spawnzomb = False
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
        elif event.type == MUSIC_END:
            play_next_song()
    clock.tick(30) #fps locked at 30, i dont wanna do 60
    screen.fill((20, 40, 25)) #green ish
    pygame.draw.circle(screen, (100, 50, 50), (x, y), 20)
    
    if startupyes == True:
        startupgif.render(screen, (0, 0))
    if startupyess == True:
        startupgifs.render(screen, (0, 0))
    x = max(10, min(x, 490))
    y = max(10, min(y, 490))
    
    if renderzombie == True:
        randomzombie()
    
    
    #text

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
        menu = 2
        renderzombie = False
    if keys[pygame.K_l]:
        resetgame()
    if keys[pygame.K_SPACE]:
        startupyes = False
        renderzombie = True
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
    if bulletmove and randozombie == 1 and bullet.colliderect(zombie.rect):
        bulletmove = False
        spawnzomb = True
        zombie = Zombie(x, y)
        score += 1
        randozombie = randozombie = random.choice(chanceszom)
    if bulletmove and randozombie == 2 and bullet.colliderect(scaredzombie.rect):
        bulletmove = False
        spawnzomb = True
        scaredzombie = ScaredZombie(x, y)
        score += 1
        randozombie = randozombie = random.choice(chanceszom)
    if bulletmove and randozombie == 3 and bullet.colliderect(bigboy.rect):
        bulletmove = False
        spawnzomb = True
        bigboy = Bigboy(x, y)
        score += 2
        randozombie = randozombie = random.choice(chanceszom)
    if bulletmove and randozombie == 4 and bullet.colliderect(brokenbubb.rect):
        bulletmove = False
        spawnzomb = True
        brokenbubb = BrokenBubb(x, y)
        score += 2
        randozombie = randozombie = random.choice(chanceszom)
    if bulletmove and randozombie == 5 and bullet.colliderect(pixi.rect):
        bulletmove = False
        spawnzomb = True
        pixi = Pixi(x, y)
        score += 4
        randozombie = randozombie = random.choice(chanceszom)
    if randozombie == 1 and player.colliderect(zombie.rect):
        resetgame()
    elif randozombie == 2 and player.colliderect(scaredzombie.rect):
        resetgame()
    elif randozombie == 3 and player.colliderect(bigboy.rect):
        resetgame()
    elif randozombie == 4 and player.colliderect(brokenbubb.rect):
        resetgame()
    elif randozombie == 5 and player.colliderect(pixi.rect):
        resetgame()
    if menu == 0:
        titleincorner = font.render("T-evil 0", True, (255, 255, 255))
        screen.blit(titleincorner, (10, 10))
        titleincornere = font.render(f"Score: {score}", True, (255, 255, 255))
        screen.blit(titleincornere, (10, 250))
        titleincornerb = font.render("Version 0.6 VerySmallUPD", True, (255, 255, 255))
        screen.blit(titleincornerb, (10, 450))
        titleincornerc = font.render("DevenWebsite", True, (255, 255, 255))
        screen.blit(titleincornerc, (320, 10))
    elif menu == 2:
        titleincornerss = font.render("TESTTESTEST", True, (255, 255, 255))
        screen.blit(titleincornerss, (10, 10))
        screen.blit(notebook1, notebook1rect)

    if startupyes == True:
        startupgif.render(screen, (0, 0))
    pygame.display.flip() #refreshs the screen every frame, i think
#DevenWebsite
pygame.quit()
