import pygame

#gia na anagnwrizei to WIDTH kai HEIGHT
WIDTH, HEIGHT = 800, 600

# Sprite Μπάλας

class Ball(pygame.sprite.Sprite):

    def __init__(self, x, y, v):

        super().__init__()

        

        # Εικόνα μπάλας
        #edw den katevasame icon gia thn mpala , opote apla kanoume draw enan kuklo
        #tou vazoume mia epifaneia , xwris surface den tha zwgrafizei 
        #pygame.SRCALPHA einai h diafneia apo to RBGA , kai to vazoume gia na mhn moutzourwnei to pisw
        #to perigramma apo thn Sprite , einai allo apo to alpha(diafaneia)
        self.image = pygame.Surface((40, 40), pygame.SRCALPHA)

        #h prwth parenthesh einai RGB 
        pygame.draw.circle(self.image, (0, 255, 0), (20, 20), 20)

        
        # Ορθογώνιο θέσης
        #to rect einai to perigramma
        self.rect = self.image.get_rect(center=(x, y))

        

        # Velocity (x, y) = Ταχύτητα σε κάθε άξονα
        #taxuthta kai stous duo aksones
        #h mpala arxika tha paei ,deksia kai katw
        self.vx = v

        self.vy = v


    #Override giati exei hdh update h Sprite alla theloume emeis na valoume allo kwdika
    def update(self):

        # Μετακίνηση

        self.rect.x += self.vx

        self.rect.y += self.vy

        #--------------------------------------------> (x)
        #|
        #|
    #  0 |------------------------------------------- (WIDTH)
        #|                                     Perigramma
        #|                                   ----------------
        #|                                   |   (top)      |
        #|                                   |(left)O(right)|
        #|                                   | (bottom)     |
        #|                                   ----------------
        #V
        #(y)

        # Αναπήδηση στους τοίχους
        #otan to x tou ginei 0 kai ginei idio me to platos , thelw na phgainei anapoda
        #otan to y tou ginei 0 kai ginie idio me to ipsos , thelw na phgainei anapoda

        #anti gia.x , vazoume left kai right, gt an valoume x , tha metraei thn mpala apo to kentro ths.
        if self.rect.left <= 0 or self.rect.right >= WIDTH:

            self.vx = -self.vx


         #anti gia.y , vazoume top kai bottom , gt an valoume y , tha metraei thn mpala apo to kentro ths.
        if self.rect.top <= 0 or self.rect.bottom >= HEIGHT:

            self.vy = -self.vy