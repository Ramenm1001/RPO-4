import pygame
import random
import math


class Snowman:
    def __init__(self, x, y, win):
        self.x = x
        self.y = y
        self.win = win

    def draw(self):
        pygame.draw.ellipse(self.win, (200, 215, 235), (self.x - 65, self.y + 135, 130, 25))

        pygame.draw.circle(self.win, (255, 255, 255), (self.x, self.y + 90), 55)
        pygame.draw.circle(self.win, (255, 255, 255), (self.x, self.y + 15), 40)
        pygame.draw.circle(self.win, (255, 255, 255), (self.x, self.y - 45), 28)

        pygame.draw.rect(self.win, (220, 30, 40), (self.x - 24, self.y - 22, 48, 12), border_radius=5)
        pygame.draw.rect(self.win, (220, 30, 40), (self.x + 8, self.y - 15, 12, 35), border_radius=3)

        pygame.draw.line(self.win, (101, 67, 33), (self.x - 35, self.y + 10), (self.x - 85, self.y - 15), 5)
        pygame.draw.line(self.win, (101, 67, 33), (self.x + 35, self.y + 10), (self.x + 85, self.y - 15), 5)

        pygame.draw.circle(self.win, (20, 20, 20), (self.x - 10, self.y - 52), 4)
        pygame.draw.circle(self.win, (20, 20, 20), (self.x + 10, self.y - 52), 4)
        pygame.draw.arc(self.win, (20, 20, 20), (self.x - 12, self.y - 45, 24, 15), 3.4, 6.0, 2)

        nose = [(self.x, self.y - 45), (self.x + 28, self.y - 40), (self.x, self.y - 37)]
        pygame.draw.polygon(self.win, (255, 120, 0), nose)

        for offset in (5, 25, 45):
            pygame.draw.circle(self.win, (30, 30, 30), (self.x, self.y + offset), 4)

        pygame.draw.polygon(self.win, (40, 110, 200), [
            (self.x - 18, self.y - 98),
            (self.x + 18, self.y - 98),
            (self.x + 22, self.y - 68),
            (self.x - 22, self.y - 68)
        ])

    def move(self):
        pass

    def update(self):
        self.move()
        self.draw()


class ChristmasTree:
    def __init__(self, x, y, win):
        self.x = x
        self.y = y
        self.win = win
        self.timer = 0

    def draw(self):
        pygame.draw.rect(self.win, (101, 67, 33), (self.x - 20, self.y + 120, 40, 60))

        pygame.draw.polygon(self.win, (20, 110, 50), [(self.x, self.y - 60), (self.x - 130, self.y + 120), (self.x + 130, self.y + 120)])
        pygame.draw.polygon(self.win, (25, 130, 60), [(self.x, self.y - 130), (self.x - 105, self.y + 40), (self.x + 105, self.y + 40)])
        pygame.draw.polygon(self.win, (30, 150, 70), [(self.x, self.y - 190), (self.x - 75, self.y - 40), (self.x + 75, self.y - 40)])

        pygame.draw.circle(self.win, (255, 215, 0), (self.x, self.y - 195), 14)

        colors = [(255, 50, 50), (255, 220, 0), (50, 180, 255), (255, 100, 220)]
        balls = [
            (self.x - 40, self.y - 70), (self.x + 35, self.y - 60),
            (self.x - 65, self.y + 10), (self.x + 10, self.y), (self.x + 65, self.y + 15),
            (self.x - 85, self.y + 90), (self.x - 20, self.y + 85), (self.x + 50, self.y + 95)
        ]
        for i, pos in enumerate(balls):
            color = colors[(i + self.timer // 20) % len(colors)]
            pygame.draw.circle(self.win, color, pos, 9)

    def move(self):
        self.timer += 1

    def update(self):
        self.move()
        self.draw()


class Snowflake:
    def __init__(self, win):
        self.win = win
        self.x = random.randint(0, 1000)
        self.y = random.randint(-1000, 0)
        self.speed = random.uniform(1.5, 4.0)
        self.size = random.randint(2, 5)

    def draw(self):
        pygame.draw.circle(self.win, (255, 255, 255), (int(self.x), int(self.y)), self.size)

    def move(self):
        self.y += self.speed
        self.x += math.sin(self.y * 0.02) * 0.5
        if self.y > 1000:
            self.y = random.randint(-50, -10)
            self.x = random.randint(0, 1000)

    def update(self):
        self.move()
        self.draw()
