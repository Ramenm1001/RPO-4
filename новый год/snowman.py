import pygame
class Snowman:
    def __init__(self, x, y, win):
        self.x = x
        self.y = y
        self.win = win

    def draw(self):
        #pygame.draw.rect(self.win, (255,255,255), (self.x, self.y, 50, 50))
        #pygame.draw.ellipse(self.win, (255,255,255), (self.x, self.y, 50, 50))
        pygame.draw.circle(self.win, (255,255,255), (self.x, self.y), 5)
        pygame.draw.circle(self.win, (255, 255, 255), (self.x, self.y+10), 7)
        pygame.draw.circle(self.win, (255, 255, 255), (self.x, self.y+20), 10)

    def move(self):
        pass
    def update(self):
        self.move()
        self.draw()