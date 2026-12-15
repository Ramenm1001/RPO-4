import pygame
class Snowman:
    def __init__(self, x, y, win):
        self.x = x
        self.y = y
        self.win = win

        self.direct = "right"

    def draw(self):
        #pygame.draw.rect(self.win, (255,255,255), (self.x, self.y, 50, 50))
        #pygame.draw.ellipse(self.win, (255,255,255), (self.x, self.y, 50, 50))
        pygame.draw.circle(self.win, (255,255,255), (self.x, self.y), 5)
        pygame.draw.circle(self.win, (255, 255, 255), (self.x, self.y+10), 7)
        pygame.draw.circle(self.win, (255, 255, 255), (self.x, self.y+20), 10)

    def move(self):
        if self.direct == "right":
            self.x += 3
            if self.x > 950:
                self.direct = "left"
        else:
            self.x -= 3
            if self.x < 50:
                self.direct = "right"
    def update(self):
        self.move()
        self.draw()