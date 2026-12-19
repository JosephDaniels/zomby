from data.settings import DEFAULT_ZOMBIE_SIZE
from data.constant import GREEN, YELLOW, RED

import math

import pygame
class Zombie(object):
    def __init__(self, x, y, size):
        self.x = x
        self.y = y
        self.vx = 0
        self.vy = 0
        self.size = size
        self.speed =  1
        self.colour = GREEN

    def get_rect(self):
        return pygame.Rect(self.x - DEFAULT_ZOMBIE_SIZE / 2, self.y - self.size / 2, self.size, self.size)

    def do_damage(self):
        if self.colour == GREEN:
            self.colour = YELLOW
        elif self.colour == YELLOW:
            self.colour = RED

    def head_toward(self, x, y):
        dx = x - self.x
        dy = y - self.y

        distance = math.sqrt(dx ** 2 + dy ** 2)

        if distance > 0:
            self.vx = self.speed * dx / distance
            self.vy = self.speed * dy / distance

    def update(self):
        if self.colour != RED:
            self.x+=self.vx
            self.y+=self.vy