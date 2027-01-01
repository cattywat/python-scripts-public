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
    pygame.draw.circle(temp,(0,0,0),(500+point[0],500+point[1]),2)
    screen.blit(temp,(0,0))
    pygame.display.flip()

while True:
    camRot = ((camRot[0]+0.001)%2*pi,camRot[1],camRot[2])
    camPos = (centre[0]+1*cos(camRot[0]),centre[1]+1*sin(camRot[0]),centre[2])
    
    screen.fill((10,110,210))

    projected = projector.bulkProject(camPos, camRot, points)
    for point in projected:
        temp = pygame.Surface((1000,1000), pygame.SRCALPHA)
        pygame.draw.circle(temp,(0,0,0),(500+point[0]*400/max(centre),500+point[1]*400/max(centre)),2)
        screen.blit(temp,(0,0))
    
    #for face in faces:
    #    try:
    #        vertices = []
    #        for point in face:
    #            if(projector.project(camPos,camRot,point)):
    #                vertices.append(projector.project(camPos,camRot,point))
    #            else:
    #                print('a')
    #                raise ValueError
    #        temp = pygame.Surface((1000,1000), pygame.SRCALPHA)
    #        pygame.draw.polygon(temp,(128,128,128),vertices)
    #        screen.blit(temp,(0,0))
    #    except ValueError:
    #        continue

    pygame.display.flip()
    for event in pygame.event.get():
        if (event.type == pygame.QUIT):
            quit()