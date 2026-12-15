import pygame
import snowman

pygame.init()

win = pygame.display.set_mode((1000, 1000))
clock = pygame.time.Clock()

scene = [
    snowman.ChristmasTree(280, 680, win),
    snowman.Snowman(680, 720, win)
]


run = True
while run:
    clock.tick(60)

    for eve in pygame.event.get():
        if eve.type == pygame.QUIT:
            run = False

    win.fill((10, 10, 25))

    pygame.draw.circle(win, (255, 250, 210), (850, 150), 55)
    pygame.draw.ellipse(win, (220, 235, 250), (-100, 780, 700, 300))
    pygame.draw.ellipse(win, (240, 248, 255), (300, 790, 800, 300))

    for obj in scene:
        obj.update()

    pygame.display.update()

pygame.quit()
