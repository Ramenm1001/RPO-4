import pygame
class Verity:
    def __init__(self, x, y, win):
        self.x = x
        self.y = y
        self.win = win

        self.direct = "right"

    def draw(self):
        #pygame.draw.rect(self.win, (255,255,255), (self.x, self.y, 50, 50))
        #pygame.draw.ellipse(self.win, (255,255,255), (self.x, self.y, 50, 50))
        pygame.draw.circle(self.win, (245,151,10), (self.x, self.y), 280)
        pygame.draw.circle(self.win, (255,201,14), (self.x, self.y), 200)
        pygame.draw.circle(self.win, (255,255,128), (self.x, self.y), 180)
        pygame.draw.circle(self.win, (255,255,215), (self.x, self.y), 120)
        pygame.draw.circle(self.win, (0, 0, 0), (self.x-100, self.y-50), 20)
        pygame.draw.circle(self.win, (0, 0, 0), (self.x+100, self.y-50), 20)
        pygame.draw.circle(self.win, (0, 0, 0), (self.x, self.y+60), 70)


    def move(self):
        if self.direct == "right":
            self.x += 100
            if self.x > 950:
                self.direct = "left"
        else:
            self.x -= 200
            if self.x < 50:
                self.direct = "right"
    def update(self):
        self.move()
        self.draw()
