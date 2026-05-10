import sys

import pygame
from pygame import Surface, Rect
from pygame.constants import K_SPACE, K_ESCAPE, K_RETURN
from pygame.font import Font

from base.const import FONT_DIRCT, COLOR_WHITE, HOW_TO_PLAY, COLOR_YELLOW, COLOR_BLUE


class How_Player():
    def __init__(self, window):
        self.window = window
        self.surf = pygame.image.load('./asset/background/howplayer_bg.png').convert_alpha()
        self.rect = self.surf.get_rect(left=0, top=0 )

    def run(self, ):

        pygame.mixer.music.load('./asset/sound/score.wav')
        pygame.mixer.music.play(-1)

        while True:
            self.window.blit(source=self.surf, dest=self.rect)
            self.howplayer_text(48, 'HOW TO PLAY', COLOR_BLUE, HOW_TO_PLAY['Title'])
            self.howplayer_text(32, 'KEYS[play1,play2]  -   ACTION', COLOR_YELLOW, HOW_TO_PLAY['Label'])
            self.howplayer_text(20, 'up, w      -   jump', COLOR_WHITE, HOW_TO_PLAY[0])
            self.howplayer_text(20, 'left, a    -   move left', COLOR_WHITE, HOW_TO_PLAY[1])
            self.howplayer_text(20, 'right, d    -   move right', COLOR_WHITE, HOW_TO_PLAY[2])

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.KEYDOWN:
                    if event.key in [K_SPACE, K_ESCAPE, K_RETURN]:
                        return

            pygame.display.flip()


    def howplayer_text(self, text_size:int, text:str, text_color:tuple, text_position:tuple):
        text_font: Font = pygame.font.Font(FONT_DIRCT, size = text_size)
        text_surf: Surface = text_font.render(text, True, text_color)
        text_rect: Rect = text_surf.get_rect(center = text_position)

        self.window.blit(source=text_surf, dest=text_rect)