
import pygame

#W
WIN_WIDTH = 576
WIN_HEIGHT = 324
#A

ANGLE = (25, -25)

#C
COLOR_ORANGE = (255, 128, 0)
COLOR_YELLOW = (255, 255, 0)
COLOR_WHITE = (255, 255, 255)
COLOR_GREEN = (0, 255, 0)
COLOR_CYAN = (0, 255, 255)
COLOR_BLUE = (128, 128, 255)


COUNT_FILE_LEVEL = { 'level1':5,
    'level2':4, 'level3':9, 'level4':4, 'level5':4, 'level6':4 }


#D

DISPLAY_NAME = {
    'level1':'Level 1',
    'level2':'Level 2',
    'level3':'Level 3',
    'level4':'Level 4',
    'level5':'Level 5',
    'level6':'Level 6', }




#E
EVENT_OBSTACLE = pygame.USEREVENT + 1

EVENT_TIMEOUT = pygame.USEREVENT + 2

ENTITY_SPEED = {
    'level_bg0':0,
    'level_bg1':1,
    'level_bg2':2,
    'level_bg3':3,
    'level_bg4':4,
    'level_bg5':4.5,
    'level_bg6':5,
    'level_bg7':5.5,
    'level_bg8':6,
    'level_bg9':6.5,
    'player1': 3,
    'player2' : 3,
    'wall1':5}

ENTITY_HEALTH = {
    'level_bg0':999,
    'level_bg1':999,
    'level_bg2':999,
    'level_bg3':999,
    'level_bg4':999,
    'level_bg5':999,
    'level_bg6':999,
    'level_bg7':999,
    'level_bg8':999,
    'level_bg9':999,
    'player1': 300,
    'player2': 300,
    'wall1':999}


ENTITY_DAMAGE ={
    'level_bg0':0,
    'level_bg1':0,
    'level_bg2':0,
    'level_bg3':0,
    'level_bg4':0,
    'level_bg5':0,
    'level_bg6':0,
    'level_bg7':0,
    'level_bg8':0,
    'level_bg9':0,
    'player1': 1,
    'player2' : 1,
    'wall1':100,
}

ENTITY_SCORE ={
    'level_bg0':0,
    'level_bg1':0,
    'level_bg2':0,
    'level_bg3':0,
    'level_bg4':0,
    'level_bg5':0,
    'level_bg6':0,
    'level_bg7':0,
    'level_bg8':0,
    'level_bg9':0,
    'player1': 0,
    'player2' : 0,
    'wall1':105,
}
#F

FONT_DIRCT = './asset/JerseyRegular.ttf'

#G
GRAVITY = 0.5
GRACE_PERIOD = 5000 #second
GAP_WALL = 150

HOW_TO_PLAY = {'Title': (WIN_WIDTH / 2, 50),
             'Label': (WIN_WIDTH / 2, 90),
             0:(WIN_WIDTH / 2, 120),
             1:(WIN_WIDTH / 2, 140),
             2:(WIN_WIDTH / 2, 160),
             }


#I

INVENCIBLE = 2000 #invencible sec 2s

#J

JUMP = {'jump': 5, 'smooth': 0.15}


#M

MENU_OPTIONS = ('NEW GAME 1P','NEW GAME 2P COMPETITIVE', 'HOW TO PLAY', 'SCORE','QUIT')

#P

PLAYER_KEY_UP = {'player1': pygame.K_UP, 'player2' : pygame.K_w}

PLAYER_KEY_LEFT = {'player1': pygame.K_LEFT, 'player2': pygame.K_a}

PLAYER_KEY_RIGHT = {'player1': pygame.K_RIGHT, 'player2': pygame.K_d}

PLAYER_DATA = {'player1':{'axis_y': 0, 'angle': 0, 'angle_target': 0}, 'player2':{'axis_y': 0, 'angle': 0, 'angle_target': 0}}


PREFIX_DIRECTORY = {
    'wall1':'obstacle',
    'player1' :'player',
    'player2':'player',
    'level1': 'level/level1',
    'level2': 'level/level2',
    'level3': 'level/level3',
    'level4': 'level/level4',
    'level5': 'level/level5',
    'level6': 'level/level6', }

#S

SPAWN_TIME = 2800
SCORE_POS = {'Title': (WIN_WIDTH / 2, 50),
             'EnterName': (WIN_WIDTH / 2, 80),
             'Label': (WIN_WIDTH / 2, 90),
             'Name': (WIN_WIDTH / 2, 110),
             0:(WIN_WIDTH / 2, 110),
             1:(WIN_WIDTH / 2, 130),
             2:(WIN_WIDTH / 2, 150),
             3:(WIN_WIDTH / 2, 170),
             4:(WIN_WIDTH / 2, 190),
             5:(WIN_WIDTH / 2, 210),
             6:(WIN_WIDTH / 2, 230),
             7:(WIN_WIDTH / 2, 250),
             8:(WIN_WIDTH / 2, 270),
             9:(WIN_WIDTH / 2, 290),
             }
#T

TIMEOUT_STEP = 100 #ms
TIMEOUT_LEVEL = 20000 #ms
#W
#WIN_WIDTH = 576
#WIN_HEIGHT = 324