"""
Author: ALDA 1405.9.27
"""

import pygame
from player_car import PlayerCar
from NPC_cars import NpcCars
from coins import Coin
from start_menu import StartMenu
from sys import exit


pygame.init()

device_info = pygame.display.Info()

HEIGHT = device_info.current_h

player_car = PlayerCar()

screen = pygame.display.set_mode((400, HEIGHT))
clock = pygame.time.Clock()

road_surface = pygame.image.load("images/road.png").convert_alpha()
road_surface = pygame.transform.scale(road_surface, (400, HEIGHT))

road_height = road_surface.get_height()
road_scroll_y = 0
road_scroll_speed = 5
score = 0


game_active = False

npc_cars_list = []
golden_coins_list = []
silver_coins_list = []

npc_spawn_timer = 0
double_npc_spawn_timer = 0
silver_coin_timer = 0
golden_coin_timer = 0

while 1:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()

    keys = pygame.key.get_pressed()

    if game_active:
        npc_spawn_timer += 1
        double_npc_spawn_timer += 1
        golden_coin_timer += 1
        silver_coin_timer += 1

        if npc_spawn_timer == 60:
            npc_spawn_timer = 0
            npc_cars_list.append(NpcCars())

        if double_npc_spawn_timer == 300:
            double_npc_spawn_timer = 0
            npc_cars_list.append(NpcCars())
            npc_cars_list.append(NpcCars())

        if player_car.is_it_out_of_road():
            player_car.play_sound(player_car.crash)
            game_active = False

        road_scroll_y += road_scroll_speed
        if road_scroll_y >= road_height:
            road_scroll_y = 0

        screen.blit(road_surface, (0, road_scroll_y))
        screen.blit(road_surface, (0, road_scroll_y - road_height))

        for car in npc_cars_list:
            if player_car.player_car_rect.colliderect(car.npc_car_rect):
                player_car.play_sound(player_car.crash)
                game_active = False
            car.spawn_npc_car(screen)
            car.npc_car_moving_update()

        npc_cars_list = [car for car in npc_cars_list if not car.is_out_of_screen()]

        player_car.spawn_player_car(screen)

        if silver_coin_timer >= 500:
            silver_coins_list.append(Coin())
            silver_coin_timer = 0

        if golden_coin_timer >= 2500:
            golden_coins_list.append(Coin())
            golden_coin_timer = 0

        for silver_coin in silver_coins_list:
            silver_coin.spawn_silver_coin(screen)
            if silver_coin.is_picked_up(
                player_car.player_car_rect, silver_coin.silver_coin_rect
            ):
                player_car.play_sound(player_car.pick_up_coin)
                player_car.display_score(screen, 50)

        for golden_coin in golden_coins_list:
            golden_coin.spawn_golden_coin(screen)
            if golden_coin.is_picked_up(
                player_car.player_car_rect, golden_coin.golden_coin_rect
            ):
                player_car.play_sound(player_car.pick_up_coin)
                player_car.display_score(screen, 250)

        silver_coins_list = [
            silver_coin
            for silver_coin in silver_coins_list
            if not silver_coin.is_picked_up(
                player_car.player_car_rect, silver_coin.silver_coin_rect
            )
        ]

        golden_coins_list = [
            golden_coin
            for golden_coin in golden_coins_list
            if not golden_coin.is_picked_up(
                player_car.player_car_rect, golden_coin.golden_coin_rect
            )
        ]

        player_car.display_score(screen)

        if keys[pygame.K_c]:
            player_car.display_score(screen, 100)

        if keys[pygame.K_a]:
            player_car.turn_to_right()

        if keys[pygame.K_w]:
            player_car.go_to_straight()
            player_car.play_sound(player_car.car_accelerate_sound)

        if keys[pygame.K_d]:
            player_car.turn_to_left()

        if keys[pygame.K_s]:
            player_car.go_to_back()
            # player_car.play_sound(player_car.car_reverse_gear_sound)
    else:
        start_menu = StartMenu()
        start_menu.display_start_text(screen)
        if keys[pygame.K_SPACE]:
            player_car.play_sound(player_car.start_engine_sound)
            player_car.spawn_player_car(screen)
            player_car.reset_player_pos()
            npc_cars_list.clear()
            golden_coins_list.clear()
            silver_coins_list.clear()
            golden_coin_timer = 0
            silver_coin_timer = 0
            game_active = True

    pygame.display.update()
    clock.tick(60)
