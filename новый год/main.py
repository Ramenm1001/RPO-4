import pygame
import Sheep

win = pygame.display.set_mode((1000, 1000))
scene = [Sheep.Sheep(500, 500, win),
         Sheep.Sheep(200, 500, win)]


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
