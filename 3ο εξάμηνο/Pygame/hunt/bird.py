import pygame
from game_settings import *      # Εισαγωγή ρυθμίσεων από το game_settings.py , to * shmainei ola
from groups import *            # Εισαγωγή των global sprite groups από το groups.py

# Sprite Πουλιού
class Bird(pygame.sprite.Sprite):
    #o kataskeuasths , pairnei to x kai to y
    def __init__(self, x, y):
        super().__init__()
        
        # Εικόνα μπάλας
        self.image = pygame.image.load("assets/bird.png").convert_alpha()
        self.image = pygame.transform.scale(self.image, (75, 75))
        #rect , to perigramma
        self.rect = self.image.get_rect()

        self.rect.x = x
        self.rect.y = y

        # Velocity (x, y) = Ταχύτητα σε κάθε άξονα
        self.vx = 5
        self.vy = 5

    def update(self):
        # Μετακίνηση
        self.rect.x += self.vx
        self.rect.y += self.vy

        # Αναπήδηση στους τοίχους
        if self.rect.left <= -200 or self.rect.right >= WIDTH+200:
            self.vx = -self.vx

            # Αναστροφή εικόνας οριζόντια
            #gia na kanei flip , mas endiaferei mono o aksonas x, o orizontios
            #sta orismata ths flip , leei pou tha ginei to flip. Oi times pou vazoume einai true kai false
            #dhladh aksonas x = True(tha ginei to flip) , aksonas y = False(den tha ginei to flip)
            self.image = pygame.transform.flip(self.image, True, False)

        if self.rect.top <= 0 or self.rect.bottom >= HEIGHT//3:
            self.vy = -self.vy

    

