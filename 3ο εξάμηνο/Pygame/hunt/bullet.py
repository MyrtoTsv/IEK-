import pygame
from game_settings import *      # Εισαγωγή ρυθμίσεων από το game_settings.py

# Sprite Σφαίρας
class Bullet(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        
        # Εικόνα σφαίρας
        self.image = pygame.image.load("assets/paw.png").convert_alpha()
        self.image = pygame.transform.scale(self.image, (50, 50))
        self.rect = self.image.get_rect()
        
        self.rect.x = x
        self.rect.y = y

        # Ταχύτητα σφαίρας
        self.vy = -8            # To - για να πάει προς τα πάνω
        
    def update(self):
        # Μετακίνηση σφαίρας
        self.rect.y += self.vy

        # Αφαίρεση σφαίρας αν βγει εκτός οθόνης
        if self.rect.bottom < 0:
            self.kill()