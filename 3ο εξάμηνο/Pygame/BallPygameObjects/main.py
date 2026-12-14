import pygame

import random

from itertools import combinations

import sys

from ball import Ball

pygame.init()



# Δημιουργία οθόνης

WIDTH, HEIGHT = 800, 600

screen = pygame.display.set_mode((WIDTH, HEIGHT))

clock = pygame.time.Clock()




# Ομάδα sprites

all_sprites = pygame.sprite.Group()

#Mporoume na ftiaskoume duo mpales , arkei na kanoune spawn se diaforetiko shmeio
ball = Ball(WIDTH // 2, HEIGHT // 2, 5)
ball2 = Ball(50, 150, 10)

#kathe antikeimeno pou ftiaxnw , to vazw sto group
all_sprites.add(ball,ball2)


#vazoume mia bool metavlhth , giati kapoia stigmh mporei na theloume na to teleiwsoume
gameOver = False

# Game Loop

while not gameOver:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:

            gameOver = True

    #kathe fora pou tha sukgrouetai mia mpala ,tha gennietai mia kainouria
    #Theloume na kanoume olous tous pithanous sunduasmous
    #kai theloume for gia na epanalamvanetai
    #Ta b1 kai b2 einai opoiesdhpote mpales den einai to ball kai to ball2
    #h python exei mia etoimh sunarthsh gia na sugkrinei olous tous pithanous sunduasmous to combinations. to ,2 einai posa objects tha sugkrinei
    for b1,b2 in combinations(all_sprites,2):
            #to b1 != b2 einai gia na mhn sugkrithoun me ton eauto tous
            if b1 != b2 and pygame.sprite.collide_circle(b1,b2):
                 tempX = b1.vx
                 tempY = b1.vy

                 b1.vx = b2.vx
                 b1.vy = b2.vy

                 b2.vx = tempX
                 b2.vy = tempY

                #vazoume orio sto poses mpales mporoun na dhmiourgithoun gt alliws yperfortwnetai kai crasharei
                 if len(all_sprites) < 5:
                     #dhmiourgia tou antikeimenou
                    newball = Ball(random.randint(50, WIDTH-50), random.randint(50, HEIGHT-50),7 )
                    all_sprites.add(newball)
                   

    all_sprites.update()

    screen.fill((30, 30, 30))

    all_sprites.draw(screen)



    pygame.display.flip()

    clock.tick(60)




pygame.quit()

sys.exit()