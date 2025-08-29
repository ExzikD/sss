from data import *
from images import *

class Button:
    def __init__(self, x, y, width, height, text, color, font, text_color):
       self.rect = pygame.Rect(x, y, width, height)
       self.text = text
       self.color = color
       self.font = font
       self.clicked = False
       self.text_color = text_color
       
    def draw(self, surface, score = ''):
        pygame.draw.rect(surface,self.color, self.rect)
        screen.blit(self.font.render(f'{self.text} {score}', True, self.text_color), (self.rect.centerx - self.font.size(self.text)[0] // 2 , self.rect.centery - self.font.size(self.text)[1] // 2))
        

    def is_clicked(self, event):
       if event.type == pygame.MOUSEBUTTONDOWN:
            if self.rect.collidepoint(event.pos):
                return True
            return False

button1 = Button(50, 50, 300, 50, "Multiply", (ORANGE), font, (BLACK))
#button2 = Button(50, 130, 300, 50, "Passive dmg", ORANGE, font, BLACK)
score_show = Button(650, 50, 300, 50, "Honey", ORANGE, font, BLACK)


while game:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            game = False
        if event.type == pygame.MOUSEBUTTONDOWN:
            if button1.rect.collidepoint(event.pos) and score > Cost:
                dmg *= 2
                score -= Cost
                Cost *= 2
            if image_rect.collidepoint(event.pos):
                score += dmg
            #if button2.rect.collidepoint(event.pos):
                #passive_dmg += 1
        if event.type == TIME:
            passive_dmg += score
            

            

            


            

    screen.fill(YELLOW)

    screen.blit(image, image_rect)

    button1.draw(screen, Cost)
    #button2.draw(screen)
    score_show.draw(screen, score)
    

    pygame.display.flip()
    clock.tick(FPS)