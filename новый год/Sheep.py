import pygame
class Sheep:
    def __init__(self, x, y, win):
        self.x = x
        self.y = y
        self.win = win

    def draw(self):
        pygame.draw.ellipse(self.win, (255, 255, 255), (self.x, self.y, 50, 50))
        pygame.draw.ellipse(self.win, (255, 255, 255), (self.x, self.y, 70, 50))
        pygame.draw.circle(self.win, (255, 255, 255), (self.x, self.y), 15)
        pygame.draw.circle(self.win, (0, 0, 0), (self.x - 5, self.y), 5)
        pygame.draw.circle(self.win, (255, 192, 203), (self.x - 15, self.y+10), 5)
        pygame.draw.line(self.win, (0, 0, 0), (self.x, self.y+50), (self.x, self.y+90), 5)




    def move(self):
        pass
    def update(self):
        self.move()
        self.draw()