#introduction to pygame
import pygame
pygame.init()
#set up window size
screen = pygame.display.set_mode((500,500))
pygame.display.set_caption("my fisrt pygame application")
background_image = pygame.transform.scale(pygame.image.load("OIP.jpg").convert(),(500,500))
glass_image = pygame.transform.scale(pygame.image.load("glass.jpg").convert(),(500,200))
glass_postion = glass_image.get_rect(center = (500//2, 500//2-30))
text = pygame.font.Font(None,36).render("hello", True, pygame.Color("black"))
text_postion = text.get_rect(center = (500//2, 500//2+100))
#loop to run until the game has quit by the user
done = True
clock = pygame.time.Clock()
while done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = False
    screen.blit(background_image,(0,0))
    screen.blit(glass_image,glass_postion)
    screen.blit(text,text_postion)
    pygame.display.flip()
    clock.tick(30)
pygame.quit()
    #make the changes visible    