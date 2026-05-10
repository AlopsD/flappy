import random

import pygame.transform
from pygame import Surface, Rect
from pygame.font import Font

from base.background import Background
from base.const import WIN_WIDTH, WIN_HEIGHT, COUNT_FILE_LEVEL, PREFIX_DIRECTORY, GAP_WALL
from base.obstacle import Obstacle
from base.player import Player


class Entity_factory:

    @staticmethod
    def get_entity(entity_type: str, position = (0,0)):
        match entity_type:
            case 'level1' | 'level2' | 'level3' | 'level4' | 'level5' | 'level6':
                list_bg = []
                for i in range (COUNT_FILE_LEVEL[entity_type]):
                    list_bg.append(Background('level_bg' + str(i), (0,0),PREFIX_DIRECTORY[entity_type]))
                    list_bg.append(Background('level_bg' + str(i), (WIN_WIDTH,0),PREFIX_DIRECTORY[entity_type]))
                return list_bg
            case 'player1':
                return  Player('player1', (10, WIN_HEIGHT / 2 - 25),PREFIX_DIRECTORY[entity_type])
            case 'player2':
                return  Player('player2', (10, WIN_HEIGHT / 2 + 25), PREFIX_DIRECTORY[entity_type])
            case 'wall1':
                gap_size = GAP_WALL
                gap_y = random.randint(80, WIN_HEIGHT - 80)
                wall_bottom = Obstacle('wall1', (WIN_WIDTH, gap_y + gap_size // 2), PREFIX_DIRECTORY[entity_type])

                wall_top = Obstacle('wall1', (WIN_WIDTH, 0), PREFIX_DIRECTORY[entity_type])
                wall_top.rect.bottom = gap_y - gap_size // 2
                wall_top.surf = pygame.transform.flip(wall_top.surf, False, True)


                return[wall_top, wall_bottom]
