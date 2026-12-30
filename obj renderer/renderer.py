import pygame
import random

screen = pygame.display.set_mode((1000,1000))

temp = pygame.Surface((1000,1000), pygame.SRCALPHA)
screen.fill((random.randint(0,255),random.randint(0,255),random.randint(0,255)))
pygame.draw.circle(temp,(0,0,0),(500,500),4)

screen.blit(temp,(0,0))
pygame.display.flip()

while True:
    for event in pygame.event.get():
        if (event.type == pygame.QUIT):
            quit()