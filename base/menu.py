import pygame

from base.const import WIN_WIDTH, MENU_OPTIONS, COLOR_WHITE, COLOR_ORANGE, FONT_DIRCT, COLOR_YELLOW


class Menu:
    def __init__(self, window):
        self.window = window
        self.surf = pygame.image.load('./asset/background/menu_bg.png').convert_alpha()
        self.rect = self.surf.get_rect(left=0, top=0)

    def run(self, ):
        menu_option = 0
        pygame.mixer_music.load('./asset/sound/menu_sound.wav')
        pygame.mixer_music.play(-1)


        while True:
            self.window.blit(source=self.surf, dest=self.rect)
            self.menu_text(50, "FLAPPY", COLOR_YELLOW, ((WIN_WIDTH / 2), 70))
            self.menu_text(40, "GAMER", COLOR_YELLOW, ((WIN_WIDTH / 2), 110))

            for i in range(len(MENU_OPTIONS)):
                if i == menu_option:
                    self.menu_text(20, MENU_OPTIONS[i], COLOR_ORANGE, ((WIN_WIDTH / 2), 150 + 25 * i))
                else:
                    self.menu_text(20, MENU_OPTIONS[i], COLOR_WHITE, ((WIN_WIDTH / 2), 150 + 25 * i))
            pygame.display.flip()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    quit()

                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_DOWN:
                        if menu_option < len(MENU_OPTIONS) - 1:
                            menu_option += 1
                        else:
                            menu_option = 0

                    if event.key == pygame.K_UP:
                        if menu_option > 0:
                            menu_option -= 1
                        else:
                            menu_option = len(MENU_OPTIONS) - 1

                    if event.key == pygame.K_RETURN:
                        return MENU_OPTIONS[menu_option]



    def menu_text(self, text_size: int, text: str, text_color: tuple, text_center_pos: tuple):
        text_font = pygame.font.Font(FONT_DIRCT, text_size)
        text_surface = text_font.render(text, True, text_color).convert_alpha()
        text_rect = text_surface.get_rect(center=text_center_pos)
        self.window.blit(source=text_surface, dest=text_rect);