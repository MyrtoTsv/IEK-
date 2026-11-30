import pygame
import sys

from game_settings import *      # Εισαγωγή ρυθμίσεων από το game_settings.py
from bird import Bird           # Εισαγωγή του bird.py
from hunter import Hunter       # Εισαγωγή του hunter.py
from groups import *            # Εισαγωγή των global sprite groups από το groups.py


pygame.init()

# Δημιουργία οθόνης
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

#Auto einai gia to background.
#phgaine sta game settings kai vriskei to background 
background = pygame.image.load(background_image_path).convert()
#vazoume scale , asxeta me to poso einai apo monh ths to background , thn kanoume scale gia na tairiazei me tis diastaseis
background = pygame.transform.scale(background, (WIDTH, HEIGHT))


# Δημιουργία αντικειμένων
#Otan ksekinhsoume to paixnidi ,  to vazoume sto kentro ths othonhs

#ta // einai gia akeraia diairesh
#(WIDTH // 2 ) to x 
#(WIDTH ,50) to y
bird = Bird(WIDTH // 2, 50)
#Mporoume na ftiaksouem kai deutero bird , arkei na mhn kanei spawn thn idia thesh me to allo
bird2 = Bird(WIDTH // 4, 10)
hunter = Hunter(WIDTH // 2, HEIGHT - 100)

# Προσθήκη στις ομάδες
#Arxika ola ta vazoume se all_sprites , gia thn update
all_sprites.add(hunter)
all_sprites.add(bird,bird2)
#otan erthei h wra gia sugkroush antikeimenwn , tote mas voleuei na exoume kai ksexwrista
birds.add(bird,bird2)
gameOver = False
# Game Loop
while not gameOver:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            gameOver = True

        if event.type == pygame.KEYDOWN:
            hunter.handle_key(event.key)

    # Ενημέρωση όλων των sprites
    all_sprites.update()

    # Έλεγχος σύγκρουσης σφαίρας με πουλί
    hits=pygame.sprite.groupcollide(birds, bullets, True, True)
    if hits:
        # Δημιουργία νέου πουλιού όταν καταστραφεί το τρέχον
        new_bird = Bird(WIDTH//2, 50)
        all_sprites.add(new_bird)
        birds.add(new_bird)

    # Σχεδίαση
    #to background ,theloume na zwgrafistei prwto , kai meta ola ta alla
    screen.blit(background, (0, 0))
    all_sprites.draw(screen)
    

    # Ανανέωση οθόνης
    pygame.display.flip()
    clock.tick(fps)


pygame.quit()
sys.exit()