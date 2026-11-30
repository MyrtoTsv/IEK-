import pygame
from bullet import Bullet
from game_settings import *      # Εισαγωγή ρυθμίσεων από το game_settings.py
from groups import *            # Εισαγωγή των global sprite groups από το groups.py

# Sprite Κυνηγού
class Hunter(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        
        # Εικόνα
        self.image = pygame.image.load("assets/black.png").convert_alpha()
        self.image = pygame.transform.scale(self.image, (100, 100))
        self.rect = self.image.get_rect()
        
        self.rect.x = x
        self.rect.y = y
        #me ti taxuthta kineitai
        self.speed = 10
        self.direction = 1  # 0: Σταθερός, -1: Αριστερά, 1: Δεξιά

    def update(self):
        #self.rect.x = pygame.mouse.get_pos()[0]-self.rect.width//2

        #pygame.key.get_pressed(), epistrefei enan pinaka apo koumpia pou patithikan.Vlepei poio plhktro patithike
        keys = pygame.key.get_pressed()
        #an to plhktro pou patithike htan to aristero velaki,
        if keys[pygame.K_LEFT]:
            #otan paw aristera , to x meiwnetai analoga mthn taxuthta pou exoume valei
            self.rect.x -= self.speed
            #elegxos an paei na vgei ektos othonhs
            if self.rect.left < 0:
                self.rect.left = 0
            #an pathseis aristera, kai den koitaze aristera, allakse kateuthunsh kai flipare kai thn eikona
            if self.direction != -1:
                self.direction = -1
                self.image = pygame.transform.flip(self.image, True, False)

        #ta idia kai gia deksia
        if keys[pygame.K_RIGHT]:
            self.rect.x += self.speed
            if self.rect.right > WIDTH:
                self.rect.right = WIDTH
            if self.direction != 1:
                self.direction = 1
                self.image = pygame.transform.flip(self.image, True, False)

    def handle_key(self, key):
        #h sfaira dhmiourgietia mono otan pathsw to space
        if key == pygame.K_SPACE:
                
            # Δημιουργία σφαίρας και προσθήκη στις ομάδες
            #dinw ta x kai y tou hunter ston kataskeuasth , gt oi sfaires tha vgoun apo ton hunter
            bullet = Bullet(self.rect.x, self.rect.y)
            all_sprites.add(bullet)
            bullets.add(bullet)

        # Μετακίνηση αριστερά/δεξιά
        ''' elif key == pygame.K_LEFT:
            self.rect.x -= self.speed
            if self.rect.left < 0:
                self.rect.left = 0
        elif key == pygame.K_RIGHT:
            self.rect.x += self.speed
            if self.rect.right > WIDTH:
                self.rect.right = WIDTH'''

