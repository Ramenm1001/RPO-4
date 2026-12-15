import pygame
class QuantumSnowman:
    def __init__(self, x, y, win):
        self.x = x
        self.y = y
        self.win = win

    def draw(self):
        pygame.draw.rect(self.win, (245,245,245), (self.x, self.y, 100, 50))
        pygame.draw.ellipse(self.win, (245,245,245), (self.x, self.y, 135, 135))
        pygame.draw.ellipse(self.win, (245, 245, 245), (self.x - 8, self.y + 100, 155, 155))
        pygame.draw.circle(self.win, (245, 245, 245), (self.x + 55, self.y - 50), 60)
        pygame.draw.circle(self.win, (245,245,245), (self.x - 20, self.y), 45)
        pygame.draw.circle(self.win, (123, 104, 238), (self.x - 20, self.y), 35)
        pygame.draw.circle(self.win, (245, 245, 245), (self.x + 150, self.y), 45)
        pygame.draw.circle(self.win, (123, 104, 238), (self.x + 150, self.y), 35)
        pygame.draw.circle(self.win, (0, 0, 0), (self.x + 75, self.y + 75), 15)
        pygame.draw.circle(self.win, (0, 0, 0), (self.x + 75, self.y + 155), 15)
        pygame.draw.circle(self.win, (0, 0, 0), (self.x + 75, self.y - 65), 12)
        pygame.draw.circle(self.win, (0, 0, 0), (self.x +  5, self.y - 65), 12)


    def move(self):
        pass
    def update(self):
        self.move()
        self.draw()