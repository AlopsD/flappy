import random
import sys

import pygame
from pygame import Surface, Rect
from pygame.font import Font

from base.const import COLOR_WHITE, WIN_HEIGHT, MENU_OPTIONS, EVENT_OBSTACLE, SPAWN_TIME, COLOR_GREEN, COLOR_CYAN, EVENT_TIMEOUT, \
    TIMEOUT_STEP, TIMEOUT_LEVEL, DISPLAY_NAME, PLAYER_DATA, FONT_DIRCT
from base.entity import Entity
from base.entity_factory import Entity_factory
from base.entity_mediator import Entity_Mediator
from base.player import Player


class Level:
    def __init__(self, window: Surface, name: str, game_option : str, player_score: list[int] , level_number:int = 1):
        self.timeout = TIMEOUT_LEVEL
        self.window = window
        self.name = name

        self.game_mode = game_option
        self.entity_list: list[Entity] = []
        self.entity_list.extend(Entity_factory.get_entity(self.name))
        player = Entity_factory.get_entity('player1')
        player.score = player_score[0]
        self.entity_list.append(player)

        if game_option in [MENU_OPTIONS[1]]:
            player = Entity_factory.get_entity('player2')
            player.score = player_score[1]

            self.entity_list.append(player)

        spawn = max(500, SPAWN_TIME - (level_number - 1) * 300)

        pygame.time.set_timer(EVENT_OBSTACLE, spawn) #SPAWN OBSTACLE
        pygame.time.set_timer(EVENT_TIMEOUT, TIMEOUT_STEP)

    def run(self, player_score: list[int]):
        pygame.mixer_music.load(f'./asset/sound/{self.name}.wav')
        pygame.mixer_music.play(-1)
        clock = pygame.time.Clock()

        heart_png = pygame.image.load('./asset/player/heart.png')
        heart_png = pygame.transform.scale(heart_png, (16,16))
        print(self.name)

        while True:
            clock.tick(60)

            for ent in self.entity_list:

                if ent.name in {'player1', 'player2'}:  #draw bird and jump efect
                    data = PLAYER_DATA[ent.name]
                    data['axis_y'], data['angle'], data['angle_target'] = ent.jump(data['axis_y'], data['angle'], data['angle_target'])

                    rotate_surf = pygame.transform.rotate(ent.surf, data['angle'])
                    self.window.blit(source=rotate_surf, dest=ent.rect)
                else:
                    self.window.blit(source=ent.surf, dest=ent.rect)

                ent.move()


                if ent.name == 'player1':
                    self.level_text(14, f'Score {ent.score}', COLOR_GREEN, (10, 20))
                    lives = ent.health // 100
                    for i in range(lives):
                        self.window.blit(heart_png, (10 + i * 20, 35))
                if ent.name == 'player2':
                    self.level_text(14, f'Score {ent.score}', COLOR_CYAN, (10, 55))
                    lives = ent.health // 100
                    for i in range(lives):
                        self.window.blit(heart_png, (10 + i * 20, 70))

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

                if event.type == EVENT_OBSTACLE:
                    result = Entity_factory.get_entity('wall1')
                    if isinstance(result, list):
                        self.entity_list.extend(result)
                    else:
                        self.entity_list.append(result)

                if event.type == EVENT_TIMEOUT:
                    self.timeout -= TIMEOUT_STEP
                    if self.timeout == 0:
                        for ent in self.entity_list:
                            if isinstance(ent, Player) and ent.name == 'player1':
                                player_score[0] = ent.score
                            if isinstance(ent, Player) and ent.name == 'player2':
                                player_score[1] = ent.score
                        return True
                found_player = False
                for ent in self.entity_list:
                    if isinstance(ent, Player):
                        found_player = True
                if not found_player:
                    return False

            self.level_text(14, f'{DISPLAY_NAME[self.name]} - Timeout: {self.timeout / 1000 :.1f}s', COLOR_WHITE, (10, 5))

            pygame.display.flip()

            Entity_Mediator.verify_collision(entity_list= self.entity_list)
            Entity_Mediator.verify_health(entity_list= self.entity_list)

    def level_text(self, text_size: int, text:str , text_color : tuple, text_position: tuple):

        text_font: Font = pygame.font.Font(FONT_DIRCT, size=text_size)

        text_surface: Surface = text_font.render(text, True, text_color).convert_alpha()

        text_rect: Rect = text_surface.get_rect(left = text_position[0], top = text_position[1])

        self.window.blit(text_surface, text_rect)
