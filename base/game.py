import pygame

from base import how_player
from base.const import WIN_WIDTH, WIN_HEIGHT, MENU_OPTIONS
from base.how_player import How_Player
from base.level import Level
from base.menu import Menu
from base.score import Score


class Game:
    def __init__(self):
        pygame.init()

        self.window = pygame.display.set_mode((WIN_WIDTH,WIN_HEIGHT))

    def run(self,):

        while True:
            score = Score(self.window)
            menu = Menu(self.window)
            howplayer = How_Player(self.window)
            menu_return = menu.run()

            if menu_return in [MENU_OPTIONS[0], MENU_OPTIONS[1]]:
                player_score = [0,0]
                levels = ['level1', 'level2', 'level3', 'level4', 'level5','level6']

                for i, level_name in enumerate(levels):
                    level = Level(self.window, level_name, menu_return, player_score, level_number = i + 1)
                    level_return = level.run(player_score)
                    if not level_return: #game over
                        break
                else:
                    #pass level
                    score.save(menu_return, player_score)

            elif menu_return in [MENU_OPTIONS[2]]:
                howplayer.run()
            elif menu_return == MENU_OPTIONS[3]:
                score.show()

            elif menu_return == MENU_OPTIONS[4]:
                pygame.quit()
                quit()
            else:
                pass

