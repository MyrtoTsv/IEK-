import pygame

import sys

from ball import Ball

pygame.init()



# Δημιουργία οθόνης

WIDTH, HEIGHT = 800, 600

screen = pygame.display.set_mode((WIDTH, HEIGHT))

clock = pygame.time.Clock()




# Ομάδα sprites

all_sprites = pygame.sprite.Group()

ball = Ball(WIDTH // 2, HEIGHT // 2)
#kathe antikeimeno pou ftiaxnw , to vazw sto group
all_sprites.add(ball)


#vazoume mia bool metavlhth , giati kapoia stigmh mporei na theloume na to teleiwsoume
gameOver = False

# Game Loop

while not gameOver:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:

            gameOver = True



    all_sprites.update()



    screen.fill((30, 30, 30))

    all_sprites.draw(screen)



    pygame.display.flip()

    clock.tick(60)




pygame.quit()

sys.exit()