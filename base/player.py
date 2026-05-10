
import pygame

from base.const import  WIN_WIDTH, ENTITY_SPEED, PLAYER_KEY_UP, PLAYER_KEY_LEFT, \
    PLAYER_KEY_RIGHT, GRAVITY, ANGLE, JUMP
from base.entity import Entity


class Player(Entity):
    def __init__(self, name : str, position : tuple, directory : str):
        super().__init__(name, position, directory)
        self.obstacles_passed = 0
        self.invincible_until = 0



    def move(self,):
        pressed_keys = pygame.key.get_pressed()
        if pressed_keys[PLAYER_KEY_LEFT[self.name]] and self.rect.left > 0:
            self.rect.centerx -= ENTITY_SPEED[self.name]

        if pressed_keys[PLAYER_KEY_RIGHT[self.name]] and self.rect.right < WIN_WIDTH:
            self.rect.centerx += ENTITY_SPEED[self.name]


    def jump(self, axis_y:int, angle: int, angle_target: int):
        pressed_keys = pygame.key.get_pressed()
        if pressed_keys[PLAYER_KEY_UP[self.name]] and self.rect.top > 0:
            axis_y = -JUMP['jump']
        axis_y += GRAVITY
        self.rect.centery += axis_y

        if axis_y > 0:
            angle_target = ANGLE[0]
        elif axis_y < 0:
            angle_target = ANGLE[1]
        angle += (angle_target - angle) * JUMP['smooth']
        return axis_y, angle, angle_target
