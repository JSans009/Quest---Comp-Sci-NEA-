import pygame
from random import randint
import time
import json
import os
import math

# Initialise pygame
pygame.init()
pygame.font.init()
font = pygame.font.Font('alagard.ttf', 26) # main menu font
is_font = pygame.font.Font('alagard.ttf', 45) # item shop title font
cd_font = pygame.font.Font('alagard.ttf', 30) #display character name font
stat_font = pygame.font.Font('alagard.ttf', 20) #item shop stat font
win_num_font = pygame.font.Font('alagard.ttf', 120) # For winning screen to display 1 char

# Create screen
screen_height = 700
screen_width = 1250
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption('Quest')

#Image Load
mm_background = pygame.image.load('main_menu.png').convert()
mm_background = pygame.transform.scale(mm_background, (1250, 700))
is_background = pygame.image.load('item_shop.png').convert()
is_background = pygame.transform.scale(is_background, (1250, 700))
save_menu = pygame.image.load('save_menu.png').convert()
save_menu = pygame.transform.scale(save_menu, (1250, 700))
save_file_img = pygame.image.load('Save File.png').convert_alpha()
save_file_img = pygame.transform.scale(save_file_img, (100, 100))
sf_name_menu_bck = pygame.image.load('sf_name_menu.png').convert()
sf_name_menu_bck = pygame.transform.scale(sf_name_menu_bck, (1250, 700))
level_select_bck = pygame.image.load('level_select.png').convert()
level_select_bck = pygame.transform.scale(level_select_bck, (1250, 700))
tutorial_bck = pygame.image.load('tutorial_bck.png').convert()
tutorial_bck = pygame.transform.scale(tutorial_bck, (1250, 700))
level1_bck = pygame.image.load('Level_1_bck.png').convert()
level1_bck = pygame.transform.scale(level1_bck, (1250, 700))
level2_bck = pygame.image.load('Level_2_bck.png').convert()
level2_bck = pygame.transform.scale(level2_bck, (1250, 700))
level3_bck = pygame.image.load('Level_3_bck.png').convert()
level3_bck = pygame.transform.scale(level3_bck, (1250, 700))
win_scrn = pygame.image.load('win_scrn.png').convert()
win_scrn = pygame.transform.scale(win_scrn,(1250,700))
death_scrn_bg = pygame.image.load('death_scrn.png').convert()
death_scrn_bg = pygame.transform.scale(death_scrn_bg,(1250, 700))
heart_img = pygame.image.load('heart.png').convert_alpha()
heart_img = pygame.transform.scale(heart_img,(45,40))
coin_img = pygame.image.load('coin.png').convert_alpha()
coin_img = pygame.transform.scale(coin_img,(50,50))
enemy_img = pygame.image.load('enemy.png').convert_alpha()
enemy_img = pygame.transform.scale(enemy_img, (72,94))
player_shot = pygame.image.load('player_shot.png').convert_alpha()
player_shot = pygame.transform.scale(player_shot,(36,16))
enemy_shot = pygame.image.load('enemy_shot.png').convert_alpha()
enemy_shot = pygame.transform.scale(enemy_shot,(18,12))


#Character Images
knight_front_img = pygame.image.load('knight_front.png').convert_alpha()
goblin_front_img = pygame.image.load('goblin_front.png').convert_alpha()
wizard_front_img = pygame.image.load('wizard_front.png').convert_alpha()
barbarian_front_img = pygame.image.load('barbarian_front.png').convert_alpha()
monk_front_img = pygame.image.load('monk_front.png').convert_alpha()
assassin_front_img = pygame.image.load('assassin_front.png').convert_alpha()

# Character Class
class Characters:
    def __init__(self,char_name, char_speed, char_attack_speed, char_jump, char_front_img, char_locked):
        self.char_name = char_name
        self.char_speed = char_speed
        self.char_attack_speed = char_attack_speed
        self.char_jump = char_jump
        self.char_front_img = char_front_img
        self.char_locked = char_locked

    def char_becomes_unlocked(self):
        self.char_locked = 'Unlocked'
        return self.char_locked

knight = Characters('The Cursed Knight', 10, 10, 10, knight_front_img, 'Unlocked')
goblin = Characters('Gruck the Goblin', 20, 8, 15, goblin_front_img, 'Locked')
wizard = Characters('Azard the Sorcerer', 8, 20, 10, wizard_front_img, 'Locked')
barbarian = Characters('Skara the Barbarian', 18, 18, 10, barbarian_front_img, 'Locked')
monk = Characters('Brother Thadeus', 16, 5, 17, monk_front_img, 'Locked')
assassin = Characters('Lilith the Assassin', 20, 18, 15, assassin_front_img, 'Locked')
#lists for the random purchase system
char_list = [knight, goblin, wizard, barbarian, monk, assassin]

#  ALL SAVE FILE CREATION,LOADING,UNLOADING stuff

def create_save_files():
    default_data = {
        'sf_name': 'New Save File',
        'current_char': 'The Cursed Knight',
        'currency': 10,
        'level_unlocked': 1,
        'unlocked_chars': ['The Cursed Knight']
    }

    for i in range(1, 4):
        file_path = f'save_file{i}.json'
        if not os.path.exists(file_path):
            with open(file_path, 'w') as f:
                json.dump(default_data, f, indent=4)

#Called here as only needed once to initial create files.
#Kept the rest as fail-safes incase file gets deleted
create_save_files()

def read_sf_details(sf_num):
    file_path = f'save_file{sf_num}.json'
    if os.path.exists(file_path):
        with open(file_path, 'r') as f:
            data = json.load(f)
            found_char = knight
            for i in char_list:
                if i.char_name == data.get('current_char'):
                    found_char = i
            return data.get('sf_name', 'New Save File'), found_char
    return 'New Save File', knight

#Current SF data in use
active_sf = 1
active_sf_name = 'New Save File'
level_unlocked = 1
S_level_unlocked = str(level_unlocked)
total_currency = 25


#locked main menu display
def locked_mm_func():
    screen.blit(mm_background, (0, 0))
    # Level Selector Button
    pygame.draw.rect(screen, (176, 124, 28), (525, 350, 200, 50), 0)
    pygame.draw.rect(screen, (112, 76, 15), (525, 350, 200, 50), 5)
    screen.blit(font.render('Level Selection', False, (0, 0, 0)), (539, 364))
    # Item Shop Button
    pygame.draw.rect(screen, (176, 124, 28), (525, 420, 200, 50), 0)
    pygame.draw.rect(screen, (112, 76, 15), (525, 420, 200, 50), 5)
    screen.blit(font.render('Marketplace', False, (0, 0, 0)), (555, 433))
    # Exit Button
    pygame.draw.rect(screen, (176, 124, 28), (525, 490, 200, 50), 0)
    pygame.draw.rect(screen, (112, 76, 15), (525, 490, 200, 50), 5)
    screen.blit(font.render('Exit', False, (0, 0, 0)), (600, 504))
    # Save File Button
    screen.blit(save_file_img, (1130, 600))
    #locked icon overlay
    locked_icon = pygame.image.load('locked.png')
    locked_icon = pygame.transform.scale(locked_icon, (1250, 700))
    screen.blit(locked_icon, (5,-20))

#main menu display
def main_menu_func():
    screen.blit(mm_background, (0, 0))
    #Level Selector Button
    pygame.draw.rect(screen, (176, 124, 28), (525, 350, 200, 50), 0)
    pygame.draw.rect(screen, (112, 76, 15), (525, 350, 200, 50), 5)
    screen.blit(font.render('Level Selection', False, (0,0,0)), (539, 364))
    #Item Shop Button
    pygame.draw.rect(screen, (176, 124, 28), (525, 420, 200, 50), 0)
    pygame.draw.rect(screen, (112, 76, 15), (525, 420, 200, 50), 5)
    screen.blit(font.render('Marketplace', False, (0,0,0)), (555, 433))
    #Exit Button
    pygame.draw.rect(screen, (176, 124, 28), (525, 490, 200, 50), 0)
    pygame.draw.rect(screen, (112, 76, 15), (525, 490, 200, 50), 5)
    screen.blit(font.render('Exit', False, (0,0,0)), (600, 504))
    #Save File Button
    screen.blit(save_file_img, (1130, 600))
    #Current Save File in Use
    current_char_mm = pygame.transform.scale(current_char.char_front_img, (115, 122))
    screen.blit(current_char_mm, (70, 520))
    pygame.draw.rect(screen, (176, 124, 28), (30, 650, 195, 40), 0)
    pygame.draw.rect(screen, (112, 76, 15), (30, 650, 195, 40), 5)
    screen.blit(stat_font.render(active_sf_name, False, (0,0,0)), (40,660))

def level_selector_func():
    screen.blit(level_select_bck,(0,0))
    #Title
    pygame.draw.rect(screen, (176, 124, 28), (0,0, 330, 70), 0)
    pygame.draw.rect(screen, (112, 76, 15), (0,0, 330, 70), 5)
    screen.blit(is_font.render('Level Selection', False, (0,0,0)), (10,15))
    #Level 1
    pygame.draw.rect(screen, (176, 124, 28), (170, 200, 230, 300), 0)
    pygame.draw.rect(screen, (112, 76, 15), (170, 200, 230, 300), 5)
    screen.blit(is_font.render('Level 1', False, (0,0,0)), (215, 215))
    screen.blit(font.render('Difficulty : X', False, (0,0,0)), (180,295))
    screen.blit(font.render('Coins Available: 3', False, (0,0,0)), (180,330))
    screen.blit(font.render('Lives : 3', False, (0,0,0)), (180,365))
    pygame.draw.rect(screen, (112, 76, 15), (235,450,100,35), 5)
    screen.blit(font.render('Play',False,(0,0,0)), (260, 455))
    #Level 2
    pygame.draw.rect(screen, (176, 124, 28), (500, 200, 230, 300), 0)
    pygame.draw.rect(screen, (112, 76, 15), (500, 200, 230, 300), 5)
    screen.blit(is_font.render('Level 2', False, (0,0,0)), (550, 215))
    screen.blit(font.render('Difficulty : XX', False, (0,0,0)), (510,295))
    screen.blit(font.render('Coins Available: 5', False, (0,0,0)), (510,330))
    screen.blit(font.render('Lives : 3', False, (0,0,0)), (510,365))
    pygame.draw.rect(screen, (112, 76, 15), (570,450,100,35), 5)
    screen.blit(font.render('Play',False,(0,0,0)), (590, 455))
    #Level 3
    pygame.draw.rect(screen, (176, 124, 28), (830, 200, 230, 300), 0)
    pygame.draw.rect(screen, (112, 76, 15), (830, 200, 230, 300), 5)
    screen.blit(is_font.render('Level 3', False, (0,0,0)), (875, 215))
    screen.blit(font.render('Difficulty : XXX', False, (0,0,0)), (840,295))
    screen.blit(font.render('Coins Available: 7', False, (0,0,0)), (840,330))
    screen.blit(font.render('Lives : 3', False, (0,0,0)), (840,365))
    pygame.draw.rect(screen, (112, 76, 15), (900,450,100,35), 5)
    screen.blit(font.render('Play',False,(0,0,0)), (920, 455))
    #Tutorial Button
    pygame.draw.rect(screen, (176, 124, 28), (500, 620, 230, 50), 0)
    pygame.draw.rect(screen, (112, 76, 15), (500, 620, 230, 50), 5)
    screen.blit(font.render('Basic Info', False, (0,0,0)), (550, 635))

def tutorial_scr():
    screen.blit(tutorial_bck, (0,0))
    screen.blit(is_font.render('Basic Info', False, (0,0,0)), (550, 110))
    screen.blit(font.render('Goal:', False, (0,0,0)), (330, 160))
    screen.blit(font.render('Get to the end of the level and escape the dungeon ', False, (0,0,0)), (330, 190))
    screen.blit(font.render('without dying. There will be monsters and obstacles', False, (0,0,0)), (330, 220))
    screen.blit(font.render('in your way and you only have a limited amount of', False, (0,0,0)), (330, 250))
    screen.blit(font.render('lives so be careful.', False, (0,0,0)), (330, 280))
    screen.blit(font.render('Keybinds:', False, (0, 0, 0)), (330, 330))
    screen.blit(font.render('Space - Jump', False, (0, 0, 0)), (330, 360))
    screen.blit(font.render('A - Move left', False, (0, 0, 0)), (330, 390))
    screen.blit(font.render('S - Crouch', False, (0, 0, 0)), (330, 420))
    screen.blit(font.render('D - Move right', False, (0, 0, 0)), (330, 450))
    screen.blit(font.render('Q - Short ranged attack', False, (0, 0, 0)), (330, 480))
    screen.blit(font.render('E - Long ranged attack', False, (0, 0, 0)), (330, 510))
    screen.blit(font.render('Esc - Pause menu', False, (0, 0, 0)), (330, 540))

def death_scrn_func():
    screen.blit(death_scrn_bg,(0,0))

#Item Shop Display
def item_shop_func():
    screen.blit(is_background, (0, 0))
    #Marketplace Sign
    pygame.draw.rect(screen, (176, 124, 28), (0,0, 300, 70), 0)
    pygame.draw.rect(screen, (112, 76, 15), (0,0, 300, 70), 5)
    screen.blit(is_font.render('Marketplace', False, (0,0,0)), (15,15))
    #Display Character Name
    screen.blit(cd_font.render(display_char.char_name, False, (0,0,0)), (30,140))
    #Display Character stats
    screen.blit(cd_font.render('Stats', False, (0,0,0)), (350, 210))
    screen.blit(stat_font.render('Movement Speed:', False, (0,0,0)), (343, 248))
    screen.blit(font.render(str(display_char.char_speed), False, (0,0,0)), (410, 270))
    screen.blit(stat_font.render('Attack Speed:', False, (0,0,0)), (343, 310))
    screen.blit(font.render(str(display_char.char_attack_speed), False, (0,0,0)), (410, 335))
    screen.blit(stat_font.render('Jump Height:', False, (0,0,0)), (343, 370))
    screen.blit(font.render(str(display_char.char_jump), False, (0,0,0)), (410, 395))
    #Display Character Image
    display_char_img = pygame.transform.scale(display_char.char_front_img, (231, 245))
    screen.blit(display_char_img, (50, 250))
    #Display Current Currency
    screen.blit(is_font.render(str(total_currency), False, (0, 0, 0)), (900, 24))
    #Purchase Button
    screen.blit(font.render('Buy random for 10?', False, (0, 0, 0)), (540, 600))
    pygame.draw.rect(screen, buy_button_colour, (525, 570, 270, 80), 5)
    #Unlocked Char Button
    screen.blit(is_font.render(display_char.char_locked, False, (0, 0, 0)), (70, 588))
    #Use Button
    screen.blit(stat_font.render('Use Character', False, (0, 0, 0)), (353, 510))
    pygame.draw.rect(screen, use_button_colour, (330,490, 180, 50), 5)

#Current Character + Item Shop Display Character
display_char = knight
current_char = knight
winning_char = knight
buy_button_colour = (112, 76, 15)
use_button_colour = (112, 76, 15)


def save_file_func():
    screen.blit(save_menu, (0, 0))
    #Display Save File sign
    pygame.draw.rect(screen, (176, 124, 28), (0, 0, 300, 70), 0)
    pygame.draw.rect(screen, (112, 76, 15), (0, 0, 300, 70), 5)
    screen.blit(is_font.render('Save Files', False, (0, 0, 0)), (15, 15))
    #Read name and char from save files
    sf1_name, sf1_current_char = read_sf_details(1)
    sf2_name, sf2_current_char = read_sf_details(2)
    sf3_name, sf3_current_char = read_sf_details(3)
    #Save slot 1
    screen.blit(is_font.render('Save Slot 1', False, (0, 0, 0)), (105, 230))
    screen.blit(font.render(sf1_name, False, (0,0,0)),(115, 300))
    display_sf1_char = pygame.transform.scale(sf1_current_char.char_front_img, (115, 122))
    screen.blit(display_sf1_char, (170, 330))
    pygame.draw.rect(screen, (176, 124, 28), (155,495,130,45), 0)
    pygame.draw.rect(screen, (112, 76, 15), (155,495,130,45), 5)
    screen.blit(font.render('Use Save',False,(0,0,0)), (170,505))
    #Save slot 2
    screen.blit(is_font.render('Save Slot 2', False, (0, 0, 0)), (505, 230))
    screen.blit(font.render(sf2_name, False, (0,0,0)),(515, 300))
    display_sf2_char = pygame.transform.scale(sf2_current_char.char_front_img, (115, 122))
    screen.blit(display_sf2_char, (570, 330))
    pygame.draw.rect(screen, (176, 124, 28), (560,495,130,45), 0)
    pygame.draw.rect(screen, (112, 76, 15), (560,495,130,45), 5)
    screen.blit(font.render('Use Save',False,(0,0,0)), (575,505))
    #Save slot 3
    screen.blit(is_font.render('Save Slot 3', False, (0, 0, 0)), (905, 230))
    screen.blit(font.render(sf3_name, False, (0,0,0)),(915, 300))
    display_sf3_char = pygame.transform.scale(sf3_current_char.char_front_img, (115, 122))
    screen.blit(display_sf3_char, (970, 330))
    pygame.draw.rect(screen, (176, 124, 28), (965,495,130,45), 0)
    pygame.draw.rect(screen, (112, 76, 15), (965,495,130,45), 5)
    screen.blit(font.render('Use Save',False,(0,0,0)), (980,505))

def sf_usr_input_page():
    screen.blit(sf_name_menu_bck, (0,0))
    #Non-editable text
    screen.blit(is_font.render('Enter Name', False, (0, 0, 0)), (505, 230))
    screen.blit(font.render(user_text, False, (0, 0, 0)), (535, 380))
    screen.blit(stat_font.render('Press Enter to continue', False, (0, 0, 0)), (525, 440))
    screen.blit(stat_font.render('Max character 17', False, (0, 0, 0)), (545, 460))

def win_screen():
    screen.blit(win_scrn,(0,0))
    #Button back to main menu
    pygame.draw.rect(screen, (176, 124, 28), (525, 490, 200, 50), 0)
    pygame.draw.rect(screen, (112, 76, 15), (525, 490, 200, 50), 5)
    screen.blit(font.render('Proceed', False, (0, 0, 0)), (580, 504))
    #Display which level was won
    str_lvl = str(current_lvl)
    text_surface = win_num_font.render(str_lvl, False, (112, 76, 15))
    screen.blit(text_surface, (610, 330))


#Main Menu Button Location Variables
level_select_button = pygame.Rect(525, 350, 200, 50)
item_shop_button = pygame.Rect(525, 420, 200, 50)
exit_button = pygame.Rect(525, 490, 200, 50)
save_file_button = pygame.Rect(1130, 600, 200, 200)
#Item Shop Button Location Variables
is_home_button = pygame.Rect(1150, 0, 100, 90)
knight_select = pygame.Rect(815, 115, 205, 170)
goblin_select = pygame.Rect(1025, 115, 205, 170)
barbarian_select = pygame.Rect(1025, 295, 205, 170)
wizard_select = pygame.Rect(815, 295, 205, 170)
monk_select = pygame.Rect(815, 475, 205, 170)
assassin_select = pygame.Rect(1025, 475, 205, 170)
purchase_button = pygame.Rect(530, 573, 263, 72)
use_button = pygame.Rect(330,490, 180, 50)
#Save File Menu Button Location Variables
sf1_use_button = pygame.Rect(155,495,130,45)
sf2_use_button = pygame.Rect(560,495,130,45)
sf3_use_button = pygame.Rect(965,495,130,45)
#Level Select Menu
tutorial_button = pygame.Rect(500, 620, 230, 50)
lvl_1_button = pygame.Rect(235,450,100,35)
lvl_2_button = pygame.Rect(570,450,100,35)
lvl_3_button = pygame.Rect(900,450,100,35)

#Screen Variables
main_menu = False
locked_mm = True
level_select = False
item_shop = False
save_file = False
sf_name_menu = False
case_open = False
button_flash = False
tutorial = False
win_screen_var = False
death_scrn = False


#Item Shop variables
start_time = 0
end_time = 0
random_roll_time = 0
#Save file variables
user_text = "New Save File"

#Array that store all objects for each level
#(X axis, Y axis, length, height)
lvl1_obj = [pygame.Rect(570,545,200,50),
            pygame.Rect(900,450,100,50),
            pygame.Rect(1250,340,60,50),
            pygame.Rect(1500, 480, 60, 140),
            pygame.Rect(2000, 380, 60, 60),
            pygame.Rect(2200, 500, 60, 120),
            pygame.Rect(2300, 350, 120, 40),
            pygame.Rect(2500, 350, 100, 40),
            pygame.Rect(2800, 350, 80, 40),
            pygame.Rect(3200, 350, 60, 40),
            pygame.Rect(3280, 600,20,20),
            pygame.Rect(4050, 400, 120, 220),   # Exit Point
            ]
lvl2_obj = [pygame.Rect(570,545,100,50),
            pygame.Rect(900,450,100,50),
            pygame.Rect(570,350,100,50),
            pygame.Rect(900,250,250,50),
            pygame.Rect(1000,300,50,325),
            pygame.Rect(1400,100,50,350),
            pygame.Rect(1200,450,250,50),
            pygame.Rect(1800,545,50,75),
            pygame.Rect(2000,445,50,175),
            pygame.Rect(2200,445,50,175),
            pygame.Rect(2400,445,25,175),
            pygame.Rect(2600,445,20,175),
            pygame.Rect(2820,445,20,175),
            pygame.Rect(3000,400,40,220),
            pygame.Rect(3200,475,50,145),
            pygame.Rect(4050, 400, 120, 220), # Exit point
            ]
lvl3_obj = [
            pygame.Rect(350,545,25,25),
            pygame.Rect(600,430,25,25),
            pygame.Rect(600, 200, 75,35), #Enemy will sit here
            pygame.Rect(800,430, 25, 25),
            pygame.Rect(1150, 430, 25, 25),
            pygame.Rect(1400, 430, 25, 25),
            pygame.Rect(1750,430,25,25),
            pygame.Rect(1850,200,75,35), #Enemy sit here
            pygame.Rect(1950,500,35,120),
            pygame.Rect(2200, 500, 25,25),
            pygame.Rect(2000,300,25,25),
            pygame.Rect(2300,400,25,25),
            pygame.Rect(2325,250,25,370),
            pygame.Rect(2350,250, 100,25),
            pygame.Rect(2600,0,25,325),
            pygame.Rect(2350,500,125,25),
            pygame.Rect(2650,500,25,25),
            pygame.Rect(2800,400,25,25),
            pygame.Rect(3100,300,25,25),
            pygame.Rect(3250,400,25,220),
            pygame.Rect(4050, 400, 120, 220),  #Exit point
            ]
lvl1_lava = [pygame.Rect(2200,619,1100,100)]
lvl2_lava = [pygame.Rect(1800,619,1400,100)]
lvl3_lava = [pygame.Rect(360,619,2920,100)]
#Co-ords, Allowed to move, time when last moved, movement change value, lifes
lvl1_enemy = [[pygame.Rect(1980, 450,150,180),True, pygame.time.get_ticks(),0,2],
              [pygame.Rect(3870,450,150,180),True, pygame.time.get_ticks(),0,2]]

lvl2_enemy = [[pygame.Rect(1030, 75, 150,180), False, pygame.time.get_ticks(),0,3],
              [pygame.Rect(1590, 450,150,180), True, pygame.time.get_ticks(),0,3],
              [pygame.Rect(3870,450,150,180), True, pygame.time.get_ticks(),0,3]]

lvl3_enemy = [[pygame.Rect(565, 25, 150,180),False, pygame.time.get_ticks(),0,4],
              [pygame.Rect(1815, 25, 150,180),False, pygame.time.get_ticks(),0,4],
              [pygame.Rect(3775, 450, 150, 180), True, pygame.time.get_ticks(),0,4]]

lvl1_coins = [pygame.Rect(1258,290,40,40),
              pygame.Rect(2010,320, 40,40),
              pygame.Rect(3210, 300, 40, 40),
              ]
lvl2_coins = [pygame.Rect(350,300,40,40),
              pygame.Rect(1000,185,40,40 ),
              pygame.Rect(1650, 250, 40,40),
              pygame.Rect(2500,525,40,40),
              pygame.Rect(3100,300,40,40),
              ]
lvl3_coins = [pygame.Rect(500,500,40,40),
              pygame.Rect(1000,250,40,40),
              pygame.Rect(1500,450,40,40),
              pygame.Rect(1800, 100,40,40),
              pygame.Rect(2190,450,40,40),
              pygame.Rect(2700,125,40,40),
              pygame.Rect(3240,50,40,40),
            ]


#LEVEL VARIABLES
in_level = False
current_lvl = 1
current_lvl_lava = lvl1_lava
current_lvl_coin = lvl1_coins
current_lvl_enemy = lvl1_enemy
player_x = 0
player_y = 500
playerx_change = 0
playery_change = 0
jumping = False
velocity = 0
view_point = 0
gravity = 0.5
jump_strength = -12
clock = pygame.time.Clock()
scroll_point = 600
current_obj = lvl1_obj
current_lifes = 3
damage_delt = False
collected_coins = 0
crouched = False
move_left = False
move_right = False


#Makes a fresh copy of the enemies so that no atributes get changed and muck things up
def make_enemies(enemy_data):
    now = pygame.time.get_ticks()
    new_enemy = []
    for coords, can_move, old_time, change, lives in enemy_data:
        new_hitbox = pygame.Rect(coords.x, coords.y, coords.width, coords.height)
        new_enemy.append([new_hitbox, can_move, now, change, lives])
    return new_enemy

#Selecting level
def load_level():
    if current_lvl == 1:
        current_bck = level1_bck
    elif current_lvl == 2:
        current_bck = level2_bck
    elif current_lvl == 3:
        current_bck = level3_bck

    #Make 2 backgrounds side by side for scroll
    bg_width = screen_width
    #find how much the screen has moved
    bg_offset = -(view_point % bg_width)
    #add 2 bck so when you go past 1 it loads the other AKA sidescroll
    screen.blit(current_bck, (bg_offset, 0))
    screen.blit(current_bck, (bg_offset + bg_width, 0))

    #Draw box for currency + display currency
    pygame.draw.rect(screen, (176, 124, 28), (0,0, 150, 60), 0)
    pygame.draw.rect(screen, (112, 76, 15), (0,0, 150, 60), 5)
    screen.blit(coin_img, (5,5))
    screen.blit(is_font.render(str(collected_coins), False, (0,0,0)), (100,12))

    #Itterate drawing objects from the arrays
    for i in current_obj:
        #Maths-y bit essential for moving with the screen on the X axis
        draw_obj = pygame.Rect(i.x - view_point, i.y, i.width, i.height)
        if i.x == 4050:
            #make the end point green to show end
            pygame.draw.rect(screen, (26, 125, 52), draw_obj)
            pygame.draw.rect(screen, (30, 40, 35), draw_obj, 3)
        else:
            pygame.draw.rect(screen, (79, 92, 82), draw_obj)
            pygame.draw.rect(screen, (30, 40, 35), draw_obj, 3)

    for i in current_lvl_lava:
        # Maths-y bit essential for moving with the screen on the X axis
        draw_lava = pygame.Rect(i.x - view_point, i.y, i.width, i.height)
        pygame.draw.rect(screen, (242, 58, 12), draw_lava)

    for i in current_lvl_coin:
        draw_coin = pygame.transform.scale(coin_img, (i.width, i.height))
        screen.blit(draw_coin, (i.x - view_point, i.y))

    for a, b , c, d , e in current_lvl_enemy:
        draw_enemy = pygame.transform.scale(enemy_img, (a.width, a.height))
        screen.blit(draw_enemy, (a.x - view_point, a.y))

    if crouched:
        #makes player crouched
        draw_player = pygame.transform.scale(current_char.char_front_img, (125, 62))
        screen.blit(draw_player, (player_x - view_point, player_y + 62))
    else:
        #Draw player + code for viewpoint when screen moves
        using_char = pygame.transform.scale(current_char.char_front_img, (125, 125))
        screen.blit(using_char, (player_x - view_point, player_y))

    # Load player Bullet Image
    for bullet_x, bullet_y, bullet_dir in player_bullets:
        screen.blit(player_shot, (bullet_x - view_point, bullet_y))

    #enemy shots
    for e_shot_x, e_shot_y, e_shot_change_x , e_shot_change_y in enemy_shots:
        screen.blit(enemy_shot, (e_shot_x - view_point, e_shot_y))


    if current_lifes == 3:
        screen.blit(heart_img,(1080,0))
        screen.blit(heart_img,(1140,0))
        screen.blit(heart_img,(1200,0))
    elif current_lifes == 2:
        screen.blit(heart_img,(1080,0))
        screen.blit(heart_img,(1140,0))
    elif current_lifes == 1:
        screen.blit(heart_img,(1080,0))


#ENEMY ATTACKS
enemy_shots = []
last_e_shot = 0
e_shot_cooldown = 1000
e_shot_speed = 5

#PLAYER ATTACKS
player_bullets = []
last_p_attack = 0
shoot_direction = 1
shot_x = 0
shot_y = 0
shot_active = False
shot_speed = 10

#Player long range attack

def player_shoot():
    global last_p_attack, shot_x, shot_y, shot_dir, player_bullets
    now = pygame.time.get_ticks()
    if now - last_p_attack >= 400:
        last_p_attack = now
        if shot_dir == 'Left':
            shot_x = player_x - player_shot.get_width()
        else:
            shot_dir = 'Right'
            shot_x = player_x + 125
        shot_y = player_y + 60
        player_bullets.append ([shot_x, shot_y, shot_dir])

# MAIN GAME LOOP
running = True
while running:
    for event in pygame.event.get():
        # Game Close when X pressed
        if event.type == pygame.QUIT:
            running = False
# Main In level code (Rest is further down)
        if in_level:
            if event.type == pygame.KEYDOWN:
                #Jumping keybinds + physics
                if (event.key == pygame.K_SPACE or event.key == pygame.K_w) and not jumping:
                    jumping = True
                    velocity = jump_strength
                #Left + Right Movement
                if event.key in (pygame.K_a, pygame.K_LEFT):
                    move_left = True
                elif event.key in (pygame.K_d, pygame.K_RIGHT):
                    move_right = True
                #PLAYER SHOOT
                if event.key == pygame.K_q:
                    shot_dir = 'Left'
                    player_shoot()
                if event.key == pygame.K_e:
                    shot_dir = 'Right'
                    player_shoot()
                #Stop moving when key not pressed
            if event.type == pygame.KEYUP:
                if event.key in (pygame.K_a, pygame.K_d, pygame.K_LEFT, pygame.K_RIGHT):
                    playerx_change = 0
                if event.key == pygame.K_d:
                    move_right = False
                if event.key == pygame.K_a:
                    move_left = False

            #Player crouching
            if event.type == pygame.KEYDOWN:
                if event.key ==pygame.K_s:
                    crouched = True
            if event.type == pygame.KEYUP:
                if event.key == pygame.K_s:
                    crouched = False


        #Keyboard Inputs for writing SF name
        if event.type == pygame.KEYDOWN and sf_name_menu:
            if event.key == pygame.K_RETURN and (len(user_text)>0 and len(user_text)<18 and (user_text != 'New Save File')):
                active_sf_name = user_text
                sf_name_menu = False
                main_menu = True
                file_path = f'save_file{active_sf}.json'

                #Save new name to file
                if os.path.exists(file_path):
                    with open(file_path, 'r') as f:
                        data = json.load(f)
                    data['sf_name'] = active_sf_name
                    with open(file_path, 'w') as f:
                        json.dump(data, f, indent=4)

            elif event.key == pygame.K_BACKSPACE:
                user_text = user_text[:-1]
            else:
                user_text += event.unicode

        #Left click Inputs
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
#Left click inputs for locked main menu
            if locked_mm:
                if save_file_button.collidepoint(event.pos):
                        locked_mm = False
                        save_file = True
#Left click inputs for main menu
            if main_menu:
                if level_select_button.collidepoint(event.pos):
                    main_menu = False
                    level_select = True
                elif item_shop_button.collidepoint(event.pos):
                    main_menu = False
                    item_shop = True
                elif exit_button.collidepoint(event.pos):
                    running = False
                elif save_file_button.collidepoint(event.pos):
                    main_menu = False
                    save_file = True
#Left click inputs for save file menu
            if save_file :
                if is_home_button.collidepoint(event.pos):
                    save_file = False
                    main_menu = True
                selected_sf = 0
                if sf1_use_button.collidepoint(event.pos):
                    selected_sf = 1
                elif sf2_use_button.collidepoint(event.pos):
                    selected_sf = 2
                elif sf3_use_button.collidepoint(event.pos):
                    selected_sf = 3

                #Open designated save file
                if selected_sf > 0:
                    active_sf = selected_sf
                    file_path = f'save_file{active_sf}.json'
                #Reads + Writes all SF data
                    if os.path.exists(file_path):
                        with open(file_path, 'r') as f:
                            data = json.load(f)
                            active_sf_name = data.get('sf_name', 'New Save File')
                            total_currency = data.get('currency', 9)
                            level_unlocked = data.get('level_unlocked', 1)

                            # Unlock/lock characters from saved list
                            unlocked_list = data.get('unlocked_chars', ['The Cursed Knight'])
                            for i in char_list:
                                if i.char_name in unlocked_list:
                                    i.char_locked = 'Unlocked'
                                else:
                                    i.char_locked = 'Locked'

                                if i.char_name == data.get('current_char'):
                                    current_char = i
                        if active_sf_name == 'New Save File':
                            save_file = False
                            sf_name_menu = True
                        else:
                            save_file = False
                            main_menu = True
#Left click inputs for save name menu
            if sf_name_menu:
                if is_home_button.collidepoint(event.pos):
                    item_shop = False
                    save_file = True
#Left click inputs for level selection screen
            if level_select:
                if is_home_button.collidepoint(event.pos):
                    level_select = False
                    main_menu = True
                if tutorial_button.collidepoint(event.pos):
                    level_select = False
                    tutorial = True
                if lvl_1_button.collidepoint(event.pos):
                    #Essential to reset all the values so no code is spilled from level to level
                    current_lvl = 1
                    current_obj = lvl1_obj
                    current_lvl_lava = lvl1_lava
                    current_lvl_coin = list(lvl1_coins)     # List makes a copy, means coins dont dissapear forever
                    current_lvl_enemy = make_enemies(lvl1_enemy)
                    view_point = 0
                    player_x = 0
                    player_y = 500
                    playerx_change = 0
                    in_level = True
                    level_select = False
                if lvl_2_button.collidepoint(event.pos):
                    current_lvl = 2
                    current_obj = lvl2_obj
                    current_lvl_lava = lvl2_lava
                    current_lvl_coin = list(lvl2_coins)
                    current_lvl_enemy = make_enemies(lvl2_enemy)
                    view_point = 0
                    player_x = 0
                    player_y = 500
                    playerx_change = 0
                    in_level = True
                    level_select = False
                if lvl_3_button.collidepoint(event.pos):
                    current_lvl = 3
                    current_obj = lvl3_obj
                    current_lvl_lava = lvl3_lava
                    current_lvl_coin = list(lvl3_coins)
                    current_lvl_enemy = make_enemies(lvl3_enemy)
                    view_point = 0
                    player_x = 0
                    player_y = 500
                    playerx_change = 0
                    in_level = True
                    level_select = False
                if in_level:
                    level_select = False
#Tutorial left click inputs
            if tutorial:
                if is_home_button.collidepoint(event.pos):
                    tutorial = False
                    level_select = True

#winning screen input
            if win_screen_var:
                current_lifes = 3
                if exit_button.collidepoint(event.pos):
                    win_screen_var = False
                    main_menu = True
#if player dies screen
            if death_scrn:
                if is_home_button.collidepoint(event.pos):
                    death_scrn = False
                    main_menu = True


#Left click inputs for item shop
            if item_shop:
                if is_home_button.collidepoint(event.pos):
                    item_shop = False
                    main_menu = True
                if knight_select.collidepoint(event.pos):
                    display_char = knight
                if goblin_select.collidepoint(event.pos):
                    display_char = goblin
                if barbarian_select.collidepoint(event.pos):
                    display_char = barbarian
                if wizard_select.collidepoint(event.pos):
                    display_char = wizard
                if monk_select.collidepoint(event.pos):
                    display_char = monk
                if assassin_select.collidepoint(event.pos):
                    display_char = assassin
                #Equips character from use button + saves current char to SF
                if use_button.collidepoint(event.pos) and display_char.char_locked == 'Unlocked':
                    current_char = display_char

                    unlocked_names = [i.char_name for i in char_list if i.char_locked == 'Unlocked']
                    save_data = {
                        'sf_name': active_sf_name,
                        'current_char': current_char.char_name,
                        'currency': total_currency,
                        'level_unlocked': level_unlocked,
                        'unlocked_chars': unlocked_names
                    }
                    with open(f'save_file{active_sf}.json', 'w') as f:
                        json.dump(save_data, f, indent=4)

                # Randomised Character Unlock (initialising)
                if purchase_button.collidepoint(event.pos) and total_currency >= 10:
                    total_currency -= 5
                    case_open = True
                    start_time = pygame.time.get_ticks()
                    random_roll_time = randint(6000, 10000)
                    end_time = start_time + random_roll_time
                elif purchase_button.collidepoint(event.pos) and total_currency < 10:
                    start_time = pygame.time.get_ticks()
                    end_time = start_time + 500
                    button_flash = True

    if in_level == False:
        move_left = False
        move_right = False
        crouched = False

#Key Section for gameplay features incl sidescrolling, collision,boundaires
    if in_level:
        if crouched:
            move_speed = 2
        else:
            move_speed = 5

        playerx_change = 0
        if move_left:
            playerx_change -= move_speed
        if move_right:
            playerx_change += move_speed

        player_x += playerx_change
        player_hitbox = pygame.Rect(player_x, player_y, 125, 125)  # Player Hitbox

        #Collide on X axis
        for i in current_obj:
            if player_hitbox.colliderect(i):
                if playerx_change > 0:  # hit left side of obj
                    player_x = i.left - 125
                elif playerx_change < 0:  # hit right side of obj
                    player_x = i.right
        #Boundaires of screen
        if player_x <= 0:
            player_x = 0
        elif player_x >= 4000:
            player_x = 4000

        velocity += gravity
        player_y += velocity
        p_shot_hitbox = pygame.Rect(shot_x, shot_y, 36, 16)

        # Player hitbox
        if crouched:
            player_hitbox = pygame.Rect(player_x, player_y + 62, 125, 63)
        else:
            player_hitbox = pygame.Rect(player_x, player_y, 125, 125)

    #Enemy hitbox for damage
        for i in current_lvl_enemy:
            enemy_coords = i[0]
            if i[1] == True:
                if player_hitbox.colliderect(enemy_coords):
                    damage_delt = True
                    player_x = 0
                    player_y = 500
                    current_lifes = current_lifes - 1
            if p_shot_hitbox.colliderect(enemy_coords):
                current_lvl_enemy.remove(i)
                collected_coins +=1

        #Collide on Y axis
        for i in current_obj:
            if player_hitbox.colliderect(i):
                if velocity > 0:  #fall onto obj
                    player_y = i.top - 125
                    velocity = 0
                    jumping = False
                elif velocity < 0:  # hit an object on Y (with head)
                    player_y = i.bottom
                    velocity = 0

        #Current floor
        if player_y >= 500:
            player_y = 500
            jumping = False
            velocity = 0

#Lava hitbox collision = Death/ restart
        for i in current_lvl_lava:
            if player_hitbox.colliderect(i):
                damage_delt = True
                player_x = 0
                player_y = 500
                current_lifes = current_lifes - 1

        if current_lifes ==0:
            in_level = False
            death_scrn = True
            current_lifes = 3
            collected_coins = 0
            total_currency -= 5

        for i in current_lvl_coin:
            if player_hitbox.colliderect(i):
                current_lvl_coin.remove(i)
                collected_coins += 1


        # side scrolling logic
        if player_x > view_point + scroll_point:
            view_point = player_x - scroll_point
        elif player_x < view_point + 200 and view_point > 0:
            view_point = player_x - 200
            if view_point < 0:
                view_point = 0

        #Check if they reach end of the level
        if player_x == 3910:
            in_level = False
            win_screen_var = True
            playerx_change = 0
            total_currency += collected_coins
            collected_coins = 0

        #make the bullets and put into the array
        for i in player_bullets[:]:
            if i[2] == 'Right':
                i[0] += shot_speed
            elif i[2] == 'Left':
                i[0] -= shot_speed
            b_rect = pygame.Rect(i[0], i[1], player_shot.get_width(), player_shot.get_height())
            removed = False
            #if bullet off the screen
            if i[0] > view_point + screen_width or i[0] + b_rect.width < view_point:
                player_bullets.remove(i)
                removed = True
            #bullets collide with an object
            if removed == False:
                for obj in current_obj:
                    if b_rect.colliderect(obj) and removed == False:    #Have to check removed again or = infinite loop
                        player_bullets.remove(i)
                        removed = True
            #bullet collide with enemy
            if removed == False:
                for enemy in current_lvl_enemy[:]:
                    if b_rect.colliderect(enemy[0]) and removed == False:
                        player_bullets.remove(i)
                        enemy[4] = enemy[4] - 1
                        if enemy[4] <= 0:
                            current_lvl_enemy.remove(enemy) #enemy gets deleted aswell
                            removed = True

#Enemy Movement
        current_time = pygame.time.get_ticks()
        enemy_move_speed = 2
        for i in current_lvl_enemy:
            enemy_rect = i[0]
            move = i[1]
            previous_time = i[2]
            enemy_change = i[3]
            if move == True:
                if current_time >= previous_time + 550:
                    choice = randint(1, 3)
                    if choice ==1:
                        enemy_change = -enemy_move_speed
                    elif choice ==2:
                        enemy_change = enemy_move_speed
                    elif choice ==3:
                        enemy_change = 0

                    i[2] = current_time
                    i[3] = enemy_change
                enemy_rect.x += enemy_change
                #enemy collision
                for o in current_obj:
                    if enemy_rect.colliderect(o):
                        if enemy_change > 0:
                            enemy_rect.right = o.left
                            enemy_change = -enemy_move_speed
                        elif enemy_change < 0:
                            enemy_rect.left = o.right
                            enemy_change = enemy_move_speed
                        enemy_change = 0
                        i[3] = enemy_change

         #enemy shoot logic
            now = pygame.time.get_ticks()
            on_screen = (enemy_rect.right > view_point) and (enemy_rect.left < view_point + screen_width) #checks if enemy is on the screen
            if on_screen and (now - last_e_shot >= 1800):
                enemy_x = enemy_rect.centerx
                enemy_y = enemy_rect.centery
                x_distance = player_x - enemy_x  # find x distance between player and enemy
                y_distance = player_y - enemy_y
                total_distance = math.hypot(x_distance, y_distance)
                if total_distance > 0 :
                    x_change = (x_distance / total_distance) * e_shot_speed
                    y_change = (y_distance / total_distance) * e_shot_speed
                    enemy_shots.append([enemy_x, enemy_y, x_change, y_change])
                    last_e_shot = now

        #makes the bullet move in direction
        for i in enemy_shots[:]:
            i[0] += i[2]
            i[1] += i[3]
            e_shot_rect = pygame.Rect(i[0], i[1], 18, 12)
            removed_e = False
            if i[0] > view_point + screen_width or i[0] + 18 < view_point:
                enemy_shots.remove(i)
                removed_e = True
            if removed_e == False:
                for obj in current_obj:
                    if e_shot_rect.colliderect(obj) and removed_e == False:  # Have to check removed again or = infinite loop
                        enemy_shots.remove(i)
                        removed_e = True
            if removed_e == False:
                if e_shot_rect.colliderect(player_hitbox):
                    damage_delt = True
                    player_x = 0
                    player_y = 500
                    current_lifes = current_lifes - 1
                    enemy_shots.remove(i)


#Item shop button flashes
    if button_flash:
        current_time = pygame.time.get_ticks()
        if current_time < end_time:
            buy_button_colour = (120,0,0)
        else:
            buy_button_colour = (112, 76, 15)
    if current_char == display_char:
        use_button_colour = (0,120,0)
    else:
        use_button_colour = (120,0,0)


#Actual part to randomise character
    if case_open:
        current_time = pygame.time.get_ticks()
        if current_time < end_time:
            buy_button_colour = (0,120,0)
            random_char = randint(0,5)
            display_char = char_list[random_char]
            winning_char = display_char
            time.sleep(0.3)
        elif current_time >= end_time:
            case_open = False
            winning_char.char_becomes_unlocked()
            buy_button_colour = (112, 76, 15)

        #Character Unlock + Save to file
        unlocked_names = [i.char_name for i in char_list if i.char_locked == 'Unlocked']
        save_data = {
            'sf_name': active_sf_name,
            'current_char': current_char.char_name,
            'currency': total_currency,
            'level_unlocked': level_unlocked,
            'unlocked_chars': unlocked_names
        }
        with open(f'save_file{active_sf}.json', 'w') as f:
            json.dump(save_data, f, indent=4)


#Display Screens
    if locked_mm:
        locked_mm_func()
    elif main_menu:
        main_menu_func()
    elif level_select:
        level_selector_func()
    elif item_shop:
        item_shop_func()
    elif save_file:
        save_file_func()
    elif sf_name_menu:
        sf_usr_input_page()
    elif tutorial:
        tutorial_scr()
    elif in_level:
        load_level()
    elif win_screen_var:
        win_screen()
    elif death_scrn:
        death_scrn_func()

    # Increase Framerate
    pygame.display.flip()
    clock.tick(60)

    pygame.display.flip()
    #End of main loop
