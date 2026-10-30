import pygame
import random
# add a new class to add custom enemys

class Zombie:#basic zombie
    def __init__(self):
        
        self.x = random.randint(50, 450)
        self.y = random.randint(50, 450)
        self.rect = pygame.Rect(0, 0, 10, 10)
        self.rect.center = (self.x, self.y)

    def gotoplayer(self, x, y):
        
        self.rect.center = (self.x, self.y)
        if self.x < x:
            self.x += 2
        elif self.x > x:
            self.x -= 2
            
        if self.y < y:
            self.y += 2
        elif self.y > y:
            self.y -= 2
    
    def drawme(self, screen):
        
        pygame.draw.circle(screen, (60, 150, 0), (self.x, self.y), 20)

class ScaredZombie:#runs away from you
    def __init__(self):
        
        self.x = random.randint(50, 450)
        self.y = random.randint(50, 450)
        self.rect = pygame.Rect(0, 0, 10, 10)
        self.rect.center = (self.x, self.y)

    def gotoplayer(self, x, y):
        
        self.rect.center = (self.x, self.y)
        if self.x < x:
            self.x -= 2
        elif self.x > x:
            self.x += 2
            
        if self.y < y:
            self.y -= 2
        elif self.y > y:
            self.y += 2
    
    def drawme(self, screen):
        
        pygame.draw.circle(screen, (60, 150, 0), (self.x, self.y), 20)