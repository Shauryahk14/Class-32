#introduction to pygame
import pygame
pygame.init()
#set up window size
screen = pygame.display.set_mode((400,500))
#loop to run until the game has quit by the user
done = False
while not done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
    #mkae the changes visible
    pygame.display.flip
    