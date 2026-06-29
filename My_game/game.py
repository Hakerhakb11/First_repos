# dosn't work. I don't care
import pygame 
import sys
import os
from random import randint

pygame.init()

game_font = pygame.font.Font(None, 50)
screen_width, screen_height = 1920, 1080
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("OH CHTO")

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
map_image = pygame.image.load(BASE_DIR + "/picture/maps.jpg")

screen_width_game, screen_height_game = 1268, 1080

player_image = pygame.image.load(BASE_DIR + "/picture/test4.png")
player_width, player_height = player_image.get_size()
player_pos_x = (screen_width_game / 2) - player_width / 2
player_pos_y = screen_height_game - player_height

player_waepon = pygame.image.load(BASE_DIR + "/picture/waep.png")
waepon_width, waepon_height = player_waepon.get_size()

villian_image = pygame.image.load(BASE_DIR + "/picture/villian.jpg")
villian_width, villian_height = villian_image.get_size()
min_val_spawn_villian = round((screen_width_game - villian_width) -
                           (screen_width_game - player_width / 2 - waepon_width / 2)) + 1
villian_pos_x = randint(min_val_spawn_villian,
                     (screen_width_game - villian_width) - min_val_spawn_villian)
villian_pos_y = 20

death_image = pygame.image.load(BASE_DIR + "/picture/death.jpg")

player_move_left, player_move_right, player2_waepon_fire, miss = False, False, False, False

waepon_step = 2
villian_step = 1.2
player_standart_step = 0.3
player_ultra_step = 2.3
player_step = player_standart_step
game_score = 0
ammo = 20
loading_images = pygame.image.load(BASE_DIR + "/picture/LOADING.png")
screen.blit(loading_images, (0, 0))
pygame.display.update()
pygame.time.wait(1000)

pygame.mixer.init()
pygame.mixer_music.load(BASE_DIR + "/picture/epic_ost2.mp3")
pygame.mixer_music.play()

while game_score != 30:
    for even in pygame.event.get():
        if even.type == pygame.QUIT:
            sys.exit()
        if even.type == pygame.KEYDOWN:
            if even.key == pygame.K_LEFT:
                player_move_left = True
            if even.key == pygame.K_RIGHT:
                player_move_right = True
            if even.key == pygame.K_UP and ammo > 0:
                waepon_pos_x = player_pos_x + player_width / 2 - waepon_width / 2
                waepon_pos_y = player_pos_y - waepon_height
                player2_waepon_fire = True
                miss = False
                ammo -= 1
            if even.key == pygame.K_DOWN:
                player_step = player_ultra_step

        if even.type == pygame.KEYUP:
            if even.key == pygame.K_LEFT:
                player_move_left = False
            if even.key == pygame.K_RIGHT:
                player_move_right = False
            if even.key == pygame.K_DOWN:
                player_step = player_standart_step

    if player_move_left and player_pos_x >= player_step:
        player_pos_x -= player_step
    if player_move_right and player_pos_x + player_width <= screen_width_game - player_step:
        player_pos_x += player_step

    if villian_pos_y > player_pos_y - villian_height:
        villian_pos_x = randint(
            min_val_spawn_villian, (screen_width_game - villian_width) - min_val_spawn_villian)
        villian_pos_y = 20
        player2_waepon_fire = False
        screen.blit(death_image, (0, 0))
        pygame.display.update()
        ammo = 8
        game_score = 0

        pygame.time.wait(3000)
        pygame.mixer_music.play()

    villian_pos_y += villian_step

    screen.blit(map_image, (0, 0))
    screen.blit(player_image, (player_pos_x, player_pos_y))
    screen.blit(villian_image, (villian_pos_x, villian_pos_y))

    if player2_waepon_fire and waepon_pos_y + waepon_height > 0:
        waepon_pos_y -= waepon_step
        screen.blit(player_waepon, (waepon_pos_x, waepon_pos_y))
        if waepon_pos_y < villian_pos_y + villian_height:
            if waepon_pos_x > villian_pos_x and waepon_pos_x < villian_pos_x + villian_width - waepon_width:
                player2_waepon_fire = False
                villian_pos_x = randint(
                    min_val_spawn_villian, (screen_width_game - villian_width) - min_val_spawn_villian)
                villian_pos_y = 20
                game_score += 1
                ammo += 1

            elif waepon_pos_x > villian_pos_x - villian_width and waepon_pos_x < villian_pos_x + villian_width and miss == False:
                miss = True
                game_miss_text = game_font.render(
                    "НАПАДАЮЩИЙ УВЕРНУЛСЯ", True, 'yellow', 4)
                screen.blit(game_miss_text, (villian_pos_x,
                            villian_pos_y + villian_height))
                pygame.display.update()
                pygame.time.wait(300)

    game_score_text = game_font.render(
        f"УБИТО НАПАДАЮЩИХ {game_score}.", True, 'white')
    screen.blit(game_score_text, (1300, 600))

    game_ammo_text = game_font.render(f"СНАРЯДОВ {ammo}.", True, 'white')
    screen.blit(game_ammo_text, (1300, 650))

    pygame.display.update()

win_image = pygame.image.load(BASE_DIR + "/picture/win.jpg")
screen.blit(win_image, (0, 0))
pygame.display.update()

pygame.mixer_music.load(BASE_DIR + "/picture/win_ost.mp3")
pygame.mixer_music.play()

pygame.time.wait(20000)

sys.exit()
