import pygame
import snowman
from kley import Verity

win = pygame.display.set_mode((1000, 1000))
scene = [snowman.Snowman(500, 750, win),
         snowman.Snowman(200, 750, win),
         Verity(100, 150, win)]


run = True
while run:
    pygame.time.delay(10)
    for eve in pygame.event.get():
        if eve.type == pygame.QUIT:
            run = False

    win.fill((63, 72, 204))
    pygame.draw.rect(win, (255,255,255), (0, 780, 1000, 1000))
    for obj in scene:
        obj.update()
    pygame.display.update()
pygame.quit()
