import pygame
import random
from tkinter import filedialog

import parser
import projector

screen = pygame.display.set_mode((1000,1000))
screen.fill((random.randint(0,255),random.randint(0,255),random.randint(0,255)))

filepath = filedialog.askopenfilename(filetypes=[('Object Files','obj')])

centre, points, faces = parser.parse(filepath)

camPos = (centre[0],centre[1],centre[2])
camRot = (0,0,0)

points = projector.bulkProject(camPos, camRot, points)

for point in points:
    temp = pygame.Surface((1000,1000), pygame.SRCALPHA)
    pygame.draw.circle(temp,(0,0,0),point,2)
    screen.blit(temp,(0,0))
    pygame.display.flip()

for face in faces:
    vertices = []
    for point in face:
        vertices.append(points[point])
    temp = pygame.Surface((1000,1000), pygame.SRCALPHA)
    colour = random.randint(1,255)
    pygame.draw.polygon(temp,(colour,colour,colour),vertices)
    screen.blit(temp,(0,0))
    pygame.display.flip()

while True:
    for event in pygame.event.get():
        if (event.type == pygame.QUIT):
            quit()