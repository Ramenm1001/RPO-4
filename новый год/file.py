import pygame
class Rat:
    def __init__(self, x, y, win):
        self.x = x
        self.y = y
        self.win = win
        self.direct = "right"



    def draw(self):
        #pygame.draw.rect(self.win, (255,255,255), (self.x, self.y, 50, 50))
        #pygame.draw.ellipse(self.win, (255,255,255), (self.x, self.y, 50, 50))
        pygame.draw.ellipse(self.win, (128,128,128), (self.x, self.y, 100, 50))
        pygame.draw.circle(self.win, (128, 128, 128), (self.x+105, self.y), 20)
        pygame.draw.circle(self.win, (128, 128, 128), (self.x+95, self.y+40), 10)
        pygame.draw.circle(self.win, (128, 128, 128), (self.x+10, self.y+45), 10)
        pygame.draw.circle(self.win, (128, 128, 128), (self.x + 90, self.y - 20), 15)
        pygame.draw.rect(self.win, (255, 187, 221), (self.x-100, self.y+25, 100, 5))
        pygame.draw.circle(self.win, (255, 128, 192), (self.x + 90, self.y - 20), 10)
        pygame.draw.circle(self.win, ( 0 , 0, 0), (self.x + 110, self.y ), 3)

    def move(self):
        if self.direct == "right":
            self.x += 10
            if self.x > 950:
                self.direct = "left"
        else:
            self.x -= 20
            if self.x < 50:
                self.direct = "right"
    def update(self):
        self.move()
        self.draw()