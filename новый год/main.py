import pygame
import snowman
from kley import Verity
from file import Rat
from quantumSnowMan import QuantumSnowman

import сhristmas_tree
win = pygame.display.set_mode((1000, 1000))
scene = [snowman.Snowman(500, 750, win),
         snowman.Snowman(200, 750, win),
         Rat(300, 750, win),
         snowman.Snowman(500, 500, win),
         QuantumSnowman(400, 650, win),
         snowman.Snowman(500, 750, win),
         snowman.Snowman(200, 750, win),
         snowman.Snowman(500, 750, win),
         snowman.Snowman(200, 750, win),
         сhristmas_tree.Tree(200, 755, win),
         сhristmas_tree.Tree(550, 755, win),
         QuantumSnowman(700, 526, win)]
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
