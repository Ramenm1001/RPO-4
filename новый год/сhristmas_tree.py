import pygame

class Tree:
    def __init__(self, x, y, win):
        self.x = x
        self.y = y
        self.win = win

        self.direct = "right"

    def draw(self):

        trunk_rect = (self.x - 8, self.y, 16, 25)
        pygame.draw.rect(self.win, (101, 67, 33), trunk_rect)

        top_tier = [
            (self.x, self.y - 95),
            (self.x - 20, self.y - 50),
            (self.x + 20, self.y - 50)
        ]
        middle_tier = [
            (self.x, self.y - 70),
            (self.x - 28, self.y - 25),
            (self.x + 28, self.y - 25)
        ]
        bottom_tier = [
            (self.x, self.y - 45),
            (self.x - 35, self.y),
            (self.x + 35, self.y)
        ]

        pygame.draw.polygon(self.win, (0, 110, 0), bottom_tier)
        pygame.draw.polygon(self.win, (0, 140, 0), middle_tier)
        pygame.draw.polygon(self.win, (0, 170, 0), top_tier)
    def update(self):
        self.draw()