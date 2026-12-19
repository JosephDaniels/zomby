
from data.settings import WORLD_WIDTH, WORLD_HEIGHT, DEFAULT_BULLET_SIZE

import pygame
class Bullet(object):
    def __init__(self, x, y, vx, vy):
        self.x, self.y = x,y
        self.size = DEFAULT_BULLET_SIZE
        self.vx, self.vy = vx, vy

    def update(self):
        self.x += self.vx
        self.y += self.vy

    def is_out_of_bounds(self):
        if self.x < 0 or self.x > WORLD_WIDTH:
            return 1
        if self.y < 0 or self.y > WORLD_HEIGHT:
            return 1
        else:
            return 0

    def get_rect(self):
        return pygame.Rect(self.x-self.size/2, self.y-self.size/2, self.size, self.size)
