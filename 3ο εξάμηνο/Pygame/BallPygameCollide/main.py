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

#Mporoume na ftiaskoume duo mpales , arkei na kanoune spawn se diaforetiko shmeio
ball = Ball(WIDTH // 2, HEIGHT // 2, 5)
ball2 = Ball(50, 150, 10)
ball3 = Ball(30,120,8)
#kathe antikeimeno pou ftiaxnw , to vazw sto group
all_sprites.add(ball,ball2,ball3)


#vazoume mia bool metavlhth , giati kapoia stigmh mporei na theloume na to teleiwsoume
gameOver = False

# Game Loop

while not gameOver:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:

            gameOver = True



    all_sprites.update()

    # Έλεγχος σύγκρουσης 
    #edw epeidh kai oi duo mpales einai sto idio group , den tha valw groupcollide , tha valw collide_circle 
    #h collide elegxei an sugkrousthkan ta perigramma ta tous(rects)

    #1os tropos
    #an oi duo mpales sugkroustoune , theloume na pane apo thn antitheth kateuthnsh
    #if pygame.sprite.collide_circle(ball,ball2):
        #ball.vx = -ball.vx
        #ball.vy = -ball.vy

        #ball2.vx = -ball2.vx
        #ball2.vy = -ball2.vy

    #2os tropos 
    #Auth h logikh einai pio swsth kai realistikh , giati otan mia mpala erxetai me megaluterh taxuthta apo thn allh , h allh pou tha sugkroustei , tha sugkroustei me thn taxuthta ths allhs
    #tha pairnei h mia mpala thn taxuthta ths allhs mpalas
    if pygame.sprite.collide_circle(ball,ball2):
        tempX = ball.vx
        tempY = ball.vy

        ball.vx = ball2.vx
        ball.vy = ball2.vy

        ball2.vx = tempX
        ball2.vy = tempY

    if pygame.sprite.collide_circle(ball,ball3):
            tempX = ball.vx
            tempY = ball.vy
    
            ball.vx = ball3.vx
            ball.vy = ball3.vy
    
            ball3.vx = tempX
            ball3.vy = tempY

    if pygame.sprite.collide_circle(ball2,ball3):
            tempX = ball2.vx
            tempY = ball2.vy
    
            ball2.vx = ball3.vx
            ball2.vy = ball3.vy
    
            ball3.vx = tempX
            ball3.vy = tempY

    screen.fill((30, 30, 30))

    all_sprites.draw(screen)



    pygame.display.flip()

    clock.tick(60)




pygame.quit()

sys.exit()