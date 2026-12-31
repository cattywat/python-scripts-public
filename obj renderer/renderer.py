import pygame
import random
from math import pi, cos, sin
from tkinter import filedialog

import parser
import projector

screen = pygame.display.set_mode((1000,1000))
screen.fill((random.randint(0,255),random.randint(0,255),random.randint(0,255)))

filepath = filedialog.askopenfilename(filetypes=[('Object Files','obj')])

centre, points, faces = parser.parse(filepath)

camPos = (centre[0],centre[1],centre[2])
camRot = (0,0,0)

projected = projector.bulkProject(camPos, camRot, points)

for point in projected:
    temp = pygame.Surface((1000,1000), pygame.SRCALPHA)
    pygame.draw.circle(temp,(0,0,0),point,2)
    screen.blit(temp,(0,0))
    pygame.display.flip()

for face in faces:
    vertices = []
    for point in face:
        vertices.append(projected[point])
    temp = pygame.Surface((1000,1000), pygame.SRCALPHA)
    colour = random.randint(1,255)
    pygame.draw.polygon(temp,(colour,colour,colour),vertices)
    screen.blit(temp,(0,0))
    pygame.display.flip()

while True:
    camRot = ((camRot[0]+0.001)%2*pi,camRot[1],camRot[2])
    camPos = (centre[0]+100*cos(camRot[0]),centre[1]+sin(camRot[0]),centre[2])
    
    screen.fill((10,110,210))

    projected = projector.bulkProject(camPos, camRot, points)
    for point in projected:
        temp = pygame.Surface((1000,1000), pygame.SRCALPHA)
        pygame.draw.circle(temp,(0,0,0),point,2)
        screen.blit(temp,(0,0))
    #for face in faces:
    #    vertices = []
    #    for point in face:
    #        vertices.append(projected[point])
    #    temp = pygame.Surface((1000,1000), pygame.SRCALPHA)
    #    pygame.draw.polygon(temp,(128,128,128),vertices)
    #    screen.blit(temp,(0,0))

    pygame.display.flip()
    for event in pygame.event.get():
        if (event.type == pygame.QUIT):
            quit()