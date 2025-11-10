import pygame
pygame.init()

HEIGHT = 600
WIDTH = 600
TITLE = "Sprites"

screen = pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption(TITLE)

rocketimage = pygame.image.load("Rocket.png")
spaceimage = pygame.image.load("Space.png")

class Rocket(pygame.sprite.Sprite)  :
    def __init__(self,image,x,y) :
        super().__init__()
        self.image = image
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

        
rocket = Rocket(rocketimage,300,300)
spritegroup = pygame.sprite.Group()
spritegroup.add(rocket)

run = True
while run == True :
    screen.blit(spaceimage,(0,0))
    spritegroup.draw(screen)
    for event in pygame.event.get() :
        if event.type == pygame.QUIT :
            run = False
        if event.type == pygame.KEYDOWN :
            if event.key == pygame.K_UP :
                rocket.rect.y -= 10
            if event.key == pygame.K_DOWN :
                rocket.rect.y += 10
            if event.key == pygame.K_LEFT :
                rocket.rect.x -= 10
            if event.key == pygame.K_RIGHT :
                rocket.rect.x += 10
        if rocket.rect.right > 600 :
            rocket.rect.right = 600
        if rocket.rect.left < 0 :
            rocket.rect.left = 0
        if rocket.rect.bottom > 600 :
            rocket.rect.bottom = 600
        if rocket.rect.top < 0 :
            rocket.rect.top = 0                    
    pygame.display.update()


