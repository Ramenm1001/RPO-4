import pygame
import snowman
from quantumSnowMan import QuantumSnowman

win = pygame.display.set_mode((1000, 1000))
scene = [snowman.Snowman(500, 500, win),
         QuantumSnowman(400, 650, win)]


run = True
while run:
    for eve in pygame.event.get():
        if eve.type == pygame.QUIT:
            run = False

    win.fill((63, 72, 204))
    for obj in scene:
        obj.update()
    pygame.display.update()
pygame.quit()
