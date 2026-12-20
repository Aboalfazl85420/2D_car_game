"""
Author: ALDA 1405.9.27
"""

import pygame
from save import SaveScore


class PlayerCar:
    def __init__(self):
        self.HEIGHT = pygame.display.Info().current_h
        self.saved_score = SaveScore()
        self.player_score = 0
        self.player_car_speed = 5
        self.player_car_surface = pygame.image.load("images/Green_supra.png")
        self.player_car_surface = pygame.transform.scale(
            self.player_car_surface, (50, 100)
        )
        self.player_car_rect = self.player_car_surface.get_rect(center=(160, 600))
        self.start_engine_sound = pygame.mixer.Sound("audios/car_engine_start.wav")
        self.crash = pygame.mixer.Sound("audios/04_braking.wav")
        self.pick_up_coin = pygame.mixer.Sound("audios/06_coin_pickup.wav")
        self.car_accelerate_sound = pygame.mixer.Sound("audios/car_accelerate_sound.wav")
        self.car_reverse_gear_sound = pygame.mixer.Sound("audios/reverse_gear_sound.wav")
            

    def display_score(self,screen, score_number=0):
        self.player_score += score_number
        score_font = pygame.font.Font(None, 30)
        score_surface = score_font.render(f"Score: {self.player_score}", False, "Yellow")
        score_rect = score_surface.get_rect(center=(300, 30))
        screen.blit(score_surface, score_rect)

        self.saved_score.is_greeter(self.player_score)

    def reset_player_pos(self):
        self.player_score = 0
        self.player_car_rect.x = 140
        self.player_car_rect.y = 600

    def play_sound(self, sound):
        sound.play()

    def spawn_player_car(self, screen):
        screen.blit(self.player_car_surface, self.player_car_rect)

    def turn_to_left(self):
        self.player_car_rect.x += self.player_car_speed

    def turn_to_right(self):
        self.player_car_rect.x -= self.player_car_speed

    def go_to_straight(self):
        self.player_car_rect.y -= self.player_car_speed

    def go_to_back(self):
        self.player_car_rect.y += self.player_car_speed

    def is_it_out_of_road(self):
        if self.player_car_rect.x <= 30 or self.player_car_rect.x >= 370 - 50:
            return True
        if self.player_car_rect.y <= 0 or self.player_car_rect.y >= self.HEIGHT - 100:
            return True
        return False
